"""Unit tests for the alarm rules in evaluate_events.py  (run: python test_events.py)."""
import numpy as np
import evaluate_events as EV

HOP, WIN, STRIDE, SEQ = 2.0, 4.0, 4, 120
STEP = STRIDE * HOP                      # 8 s between decisions


def make(n, on_ranges):
    """probs with alert prob 0.9 inside the given (t0,t1) second-ranges, 0.02 elsewhere."""
    t = EV.decision_times(n, SEQ, STRIDE, HOP, WIN)
    P = np.zeros((n, 4)); P[:, 0] = 0.98; P[:, 1] = 0.02
    for a, b in on_ranges:
        m = (t >= a) & (t < b)
        P[m, 0], P[m, 1] = 0.1, 0.9
    return t, P


def run(on_ranges, seizures=((2400.0, 2460.0),), n=500, **kw):
    t, P = make(n, on_ranges)
    p = EV.EventParams(smooth_k=1, **kw)
    return EV.evaluate_file(t, P, list(seizures), p, STEP, "f.edf")


def test_hit_inside_window():
    r = run([(1700, 1900)])
    z = r["seizures"][0]
    assert z["outcome"] == "hit" and 600 < z["lead_s"] < 760, z
    assert r["n_fa"] == 0

def test_early_alarm_persisting_is_not_hit_but_reported():
    r = run([(600, 1900)])                          # starts 30 min early, stays on into window
    z = r["seizures"][0]
    assert z["outcome"] == "early_alarm_persisting" and not z["hit"], z
    assert z["early_alarm_start_s"] is not None and z["early_alarm_start_s"] < 2400 - 1200
    assert r["n_fa"] == 1 and r["n_fa_early_persisting"] == 1
    assert r["alarms"][0]["persists_into_window"]
    s = EV.summarize({"seizures": r["seizures"], "alarms": r["alarms"], "n_fa": r["n_fa"],
                      "n_fa_early_persisting": r["n_fa_early_persisting"], "exposure_h": r["exposure_h"]})
    assert s["sensitivity"] == 0 and s["sens_lenient"] == 1

def test_short_early_alarm_that_switches_off_is_plain_fa_and_miss():
    r = run([(600, 700)])
    assert r["seizures"][0]["outcome"] == "miss"
    assert r["n_fa"] == 1 and r["n_fa_early_persisting"] == 0

def test_startup_on_is_not_an_alarm():
    t, _ = make(500, [])
    r = run([(0, 1300)])
    assert all(a["t_s"] > t[0] for a in r["alarms"])
    assert r["n_alarm_edges"] == 0 and r["n_fa"] == 0

def test_refractory_merges_close_false_alarms():
    r = run([(600, 640), (900, 940)])               # 300 s apart < 600 s
    assert r["n_alarm_edges"] == 2 and r["n_fa"] == 1
    assert sum(a["counted_fa"] for a in r["alarms"]) == 1

def test_far_apart_false_alarms_count_twice():
    r = run([(500, 540), (1100, 1140)])             # >600 s apart, both before the 1200 s window
    assert r["n_fa"] == 2

def test_ictal_and_postictal_alarms_not_false():
    r = run([(2410, 2440), (2500, 2530)])           # inside seizure, inside post_excl
    kinds = [a["kind"] for a in r["alarms"]]
    assert kinds == ["during_seizure", "postictal_excluded"] and r["n_fa"] == 0
    assert r["seizures"][0]["ictal_detected"]

def test_postictal_phase_split():
    sz = [(2400.0, 2460.0)]
    assert EV.phase_bin(2420, sz) == "during seizure"
    assert EV.phase_bin(2300, sz) == "0-20 min before onset"
    assert EV.phase_bin(900, sz) == ">20 min before onset"
    assert EV.phase_bin(2460 + 900, sz) == "10-20 min after offset"
    assert EV.phase_bin(100, []) == "no seizure in file"

def test_threshold_selection_uses_only_given_probs():
    n = 500
    t, P = make(n, [(1700, 1900)])
    groups = np.zeros(n, int)
    thr, info = EV.select_threshold(P, groups, ["f.edf"], {"f.edf": [(2400.0, 2460.0)]},
                                    SEQ, STRIDE, HOP, WIN, smooth_k=1, fa_target=0.5)
    assert thr in EV.THR_GRID and info["table"][0]["sens"] == 1.0

def test_persistence_drops_blips_and_delays_alarm():
    t, P = make(500, [(1700, 1716), (1900, 2100)])          # 16 s blip (2 decisions), 200 s run
    p = EV.EventParams(smooth_k=1, min_on_n=3)
    r = EV.evaluate_file(t, P, [(2400.0, 2460.0)], p, STEP, "f.edf")
    assert r["n_alarm_edges"] == 1, r["alarms"]
    first_on = t[np.where(P[:, 1] > 0.5)[0][np.searchsorted(t[P[:, 1] > 0.5], 1900)]]
    assert abs(r["alarms"][0]["t_s"] - (first_on + 2 * STEP)) < 1e-6      # confirmed after 3 decisions
    p1 = EV.EventParams(smooth_k=1, min_on_n=1)
    assert EV.evaluate_file(t, P, [(2400.0, 2460.0)], p1, STEP, "f.edf")["n_alarm_edges"] == 2

def test_context_zone_alarm_is_not_a_false_alarm():
    t, P = make(500, [(300, 400)])
    p = EV.EventParams(smooth_k=1)
    base = EV.evaluate_file(t, P, [], p, STEP, "f.edf")
    assert base["n_fa"] == 1
    r = EV.evaluate_file(t, P, [], p, STEP, "f.edf", ctx_seizures=[(1000.0, 1100.0)])   # pre-zone 0..1000 s
    assert r["n_fa"] == 0 and r["alarms"][0]["kind"] == "ctx_zone"
    assert r["exposure_h"] < base["exposure_h"]

def test_sph_excludes_too_late_alarms_from_hits():
    r = run([(2200, 2300)], sph_sec=300.0)          # alarm ~200 s before onset, inside the 300 s horizon
    assert r["seizures"][0]["outcome"] == "miss"
    assert r["alarms"][0]["kind"] == "pre_onset_sph" and r["n_fa"] == 0

if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fns:
        f(); print("ok  ", f.__name__)
    print(f"{len(fns)} tests passed")