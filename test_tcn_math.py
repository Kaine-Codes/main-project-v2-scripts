"""
test_tcn_math.py  --  numerical checks of the eeg_tcn.py convolution maths (read-only; changes nothing)

Builds EXACTLY the model run_loso.py trains (80 inputs, channel_sizes 32,32,48,48,64,64, kernel 3, 1 conv per block,
LayerNorm, last-timestep readout) and checks:
  1  depthwise-separable parameter formula  C_in*K + C_in*C_out + C_out  per layer, and the total parameter count
  2  causality: perturbing inputs at t >= t0 never changes conv-stack outputs at t < t0
  3  output length == input length (padding + Chomp1d)
  4  receptive field: theory (1 + convs_per_block*(K-1)*sum(d)) == gradient-measured RF, for the current and old configs
  5  the last output sees all 120 input steps (RF 127 >= seq_len 120)
  6  ChannelLayerNorm normalises over channels independently at every timestep
  7  optional self-attention is NOT causal (documents why it must stay off for streaming)
  8  sliding 120-step window vs one long pass: tiny difference because RF (127) > window (120)
  9  --conv standard: causal, same RF and output shape, 52,212 params; default stays depthwise
Run:  python test_tcn_math.py      (needs torch; CPU is fine, takes a few seconds)
"""
import contextlib
import io

import torch

import eeg_tcn as T

IN_F, SEQ = 80, 120
SIZES = (32, 32, 48, 48, 64, 64)


def build(**kw):
    a = dict(in_channels=IN_F, kernel_size=3, dropout=0.2, channel_sizes=SIZES, convs_per_block=1, readout="last",
             norm="layer")
    a.update(kw)
    with contextlib.redirect_stdout(io.StringIO()):
        return T.EEG_TCN(**a).eval()


def measured_rf(model, length=300):
    x = torch.randn(1, model.in_channels, length, requires_grad=True)
    model.tcn(x)[0, :, -1].sum().backward()
    nz = torch.nonzero(x.grad[0].abs().sum(0) > 0).flatten()
    return int(nz.max() - nz.min() + 1)


def test_param_formula():
    m = build()
    total_dsc = 0
    for b in m.tcn:
        dw, pw = b.conv1.depthwise, b.conv1.pointwise
        ci, co, k = dw.in_channels, pw.out_channels, dw.kernel_size[0]
        got = sum(p.numel() for p in dw.parameters()) + sum(p.numel() for p in pw.parameters())
        assert got == ci * k + ci * co + co, (ci, co, got)
        total_dsc += got
    assert m.count_parameters() == 23940, m.count_parameters()
    print(f"ok   1 DSC formula holds per layer; conv params {total_dsc}, total model {m.count_parameters()}")


def test_causality_and_length():
    torch.manual_seed(0)
    m = build()
    x = torch.randn(4, IN_F, SEQ)
    with torch.no_grad():
        y = m.tcn(x)
        assert y.shape[-1] == SEQ
        for t0 in (1, 10, 60, SEQ - 1):
            x2 = x.clone()
            x2[:, :, t0:] += 5 * torch.randn_like(x2[:, :, t0:])
            assert torch.equal(m.tcn(x2)[:, :, :t0], y[:, :, :t0]), t0
    print("ok   2-3 conv stack is strictly causal; output length preserved")


def test_receptive_field():
    torch.manual_seed(0)
    m = build()
    assert m.receptive_field() == measured_rf(m) == 127
    old = build(convs_per_block=2, channel_sizes=(32, 32, 48, 48))
    assert old.receptive_field() == measured_rf(old) == 61
    x = torch.randn(1, IN_F, SEQ, requires_grad=True)
    m.tcn(x)[0, :, -1].sum().backward()
    assert int((x.grad[0].abs().sum(0) > 0).sum()) == SEQ
    print("ok   4-5 RF formula matches the graph (127 current, 61 old default); last output sees all 120 steps")


def test_layernorm_axis():
    ln = build().tcn[0].norm1
    with torch.no_grad():
        o = ln(torch.randn(2, 32, 7) * 3 + 5)
    assert o.mean(1).abs().max() < 1e-5 and (o.std(1, unbiased=False) - 1).abs().max() < 1e-3
    print("ok   6 ChannelLayerNorm: zero mean / unit std over channels at each timestep (no mixing over time)")


def test_attention_not_causal():
    torch.manual_seed(0)
    m = build(use_attention=True)
    x = torch.randn(2, IN_F, SEQ)
    with torch.no_grad():
        a = m.attention(m.tcn(x))
        x2 = x.clone()
        x2[:, :, 100:] += 5 * torch.randn_like(x2[:, :, 100:])
        b = m.attention(m.tcn(x2))
    assert (a[:, :, :100] - b[:, :, :100]).abs().max() > 1e-3
    print("ok   7 self-attention mixes future steps into earlier ones (non-causal) -- keep it off for streaming")


def test_window_vs_long_pass():
    torch.manual_seed(0)
    m = build()
    with torch.no_grad():
        xs = torch.randn(1, IN_F, 400)
        diff = (m.tcn(xs[:, :, -SEQ:])[:, :, -1] - m.tcn(xs)[:, :, -1]).abs().max().item()
    assert diff < 0.1
    print(f"ok   8 120-step window vs long pass differ by {diff:.4f} (7 RF steps fall on zero padding); "
          f"deploy by feeding the same 120-window sequence")


def test_standard_conv():
    torch.manual_seed(0)
    assert build().conv == "depthwise"
    m = build(conv="standard")
    assert m.count_parameters() == 52212, m.count_parameters()
    for b in m.tcn:
        c = b.conv1.conv
        assert sum(p.numel() for p in c.parameters()) == c.in_channels * c.out_channels * 3 + c.out_channels
    x = torch.randn(2, IN_F, SEQ)
    with torch.no_grad():
        y = m.tcn(x)
        x2 = x.clone()
        x2[:, :, 60:] += 5 * torch.randn_like(x2[:, :, 60:])
        assert y.shape == (2, 64, SEQ) and torch.equal(m.tcn(x2)[:, :, :60], y[:, :, :60])
    assert m.receptive_field() == measured_rf(m) == 127
    print("ok   9 --conv standard: causal, RF 127, 52,212 params; default conv is depthwise")


if __name__ == "__main__":
    for f in (test_param_formula, test_causality_and_length, test_receptive_field, test_layernorm_axis,
              test_attention_not_causal, test_window_vs_long_pass, test_standard_conv):
        f()
    print("all TCN math checks passed")