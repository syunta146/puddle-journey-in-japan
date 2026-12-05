#!/usr/bin/env python3
"""横動画用の環境音 v3：雨を「粒の集まり」として作る（ザーという雑音に聞こえないように）。

全体の仕組み：
- 台本（強弱・静かな区間・BGMの位置）は v2 と同じ考え方
- 雨は、フィルターをかけた雑音ではなく、雨粒1つ1つの音を大量に重ねて作る
    遠くの雨  : 1秒に数百〜千粒の小さな粒。低め（300〜1500Hz）で、やわらかい「サー」になる
    近くの雨  : 窓や屋根に当たる「パラパラ」。共鳴する音（700〜2500Hz）をランダムに鳴らす
    すぐそばの雨粒 : 1秒に数粒、はっきり聞こえる「ポツッ」（水の中の泡が鳴る音＝少し音程が上がる短い音）
    しずく   : ときどき落ちる大きめの「ポトン」
- 全部に小さな部屋の響き（リバーブ）をかけ、6kHz以上の耳に刺さる帯域は落とす
- フィルターも響きも状態を持ち越しながら10秒ずつ作るので、つなぎ目がない
- 走行音・BGMは v2 と同じ

例: python3 lf_ambient3.py amb3.wav --duration 3620 --variant soft
"""
import argparse
import wave

import numpy as np
from scipy import signal

SR = 44100
CTRL = 10
CHUNK = 10.0


def smooth_noise(rng, n, periods, lo, hi):
    t = np.arange(n) / CTRL
    y = sum(rng.uniform(0.5, 1.0) * np.sin(2 * np.pi * t / p + rng.uniform(0, 6.28)) for p in periods)
    y = (y - y.min()) / (y.max() - y.min() + 1e-9)
    return lo + (hi - lo) * y


def lull_curve(rng, n, total, gap=(150, 300), length=(25, 45), ramp=8.0):
    t = np.arange(n) / CTRL
    c = np.zeros(n)
    starts = []
    s = rng.uniform(100, 160)
    while s < total - 90:
        L = rng.uniform(*length)
        starts.append((s, L))
        c = np.maximum(c, np.minimum(np.clip((t - s) / ramp, 0, 1), np.clip((s + L - t) / ramp, 0, 1)))
        s += L + rng.uniform(*gap)
    return c * c * (3 - 2 * c), starts


class Filt:
    """状態を持ち越す SOS フィルター（チャンネルごと）。"""
    def __init__(self, sos):
        self.sos = sos
        self.zi = None

    def __call__(self, x):
        if self.zi is None:
            self.zi = signal.sosfilt_zi(self.sos) * 0.0
        y, self.zi = signal.sosfilt(self.sos, x, zi=self.zi)
        return y


class Tail:
    """長い音（雨粒の余韻・リバーブ）を次のチャンクへ持ち越す。"""
    def __init__(self):
        self.buf = np.zeros(0)

    def add(self, full, n):
        """full: このチャンク開始からの音（n より長くてよい）。n サンプル分を返し、残りは持ち越す。"""
        L = max(len(full), len(self.buf))
        acc = np.zeros(L)
        acc[:len(full)] += full
        acc[:len(self.buf)] += self.buf
        self.buf = acc[n:].copy()
        out = acc[:n]
        if len(out) < n:
            out = np.pad(out, (0, n - len(out)))
        return out


def poisson_impulses(rng, rate_curve, scale=1.0):
    """サンプルごとの密度（回/秒）に従ってランダムな位置・強さのインパルス列を作る。"""
    n = len(rate_curve)
    p = np.clip(rate_curve / SR, 0, 1)
    hit = rng.random(n) < p
    imp = np.zeros(n)
    k = int(hit.sum())
    imp[hit] = rng.exponential(1.0, k) ** 1.3 * scale * rng.choice([-1, 1], k)
    return imp


def bubble(rng, f0, amp, tau):
    """水面に落ちた雨粒の音：短いクリック＋少し音程が上がって消える正弦波。"""
    L = int(SR * tau * 6)
    t = np.arange(L) / SR
    rise = rng.uniform(0.08, 0.35)
    f = f0 * (1 + rise * (1 - np.exp(-t / (tau * 2))))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t / tau) * np.minimum(t / 0.0006, 1)
    click = rng.standard_normal(min(L, 60)) * np.exp(-np.arange(min(L, 60)) / 12) * 0.3
    s[:len(click)] += click
    return amp * s


def make_ir(rng, seconds=1.6, tau=0.38):
    n = int(SR * seconds)
    t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t / tau)
    ir = signal.sosfilt(signal.butter(2, 3500, "low", fs=SR, output="sos"), ir)
    ir[: int(0.012 * SR)] = 0           # 少しだけ遅れて響き始める
    return ir / np.sqrt(np.sum(ir ** 2))


# --- BGM（v2 と同じ） ---
BASE = 261.63 * 2 ** (-5 / 12)
MOTIF = [(0, 0.0), (2, 0.7), (4, 1.4), (7, 2.2), (4, 3.1)]


def epiano(freq, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    mod = np.sin(2 * np.pi * freq * t) * 0.8 * np.exp(-t / 0.5)
    return amp * np.sin(2 * np.pi * freq * t + mod) * np.minimum(t / 0.01, 1) * np.exp(-t / 1.8)


def pad(freqs, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * (f + d) * t) for f in freqs for d in (-0.4, 0, 0.4)) / (len(freqs) * 3)
    return amp * s * np.clip(np.minimum(t / 3, 1) * np.minimum((dur - t) / 3, 1), 0, 1)


def rin(freq, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * freq * r * t) * np.exp(-t / (3.5 / (k + 1)))
            for k, (r, a) in enumerate([(1, 1), (2.76, 0.45), (5.4, 0.2), (8.9, 0.08)]))
    return amp * s * np.minimum(t / 0.003, 1)


def phrase(v):
    buf = np.zeros(int(14 * SR))

    def add(sig, st):
        i = int(st * SR)
        j = min(len(buf), i + len(sig))
        buf[i:j] += sig[: j - i]
    chords = [(0, 7, 16), (0, 9, 16), (-3, 4, 12), (2, 9, 14)]
    add(rin(BASE * 4, 6.0, 0.16), 0.0)
    for semi, off in MOTIF:
        add(epiano(BASE * 2 ** ((semi + 12) / 12), 4.0, 0.2), 1.0 + off)
    add(pad([BASE * 2 ** (s / 12) for s in chords[v % 4]], 11.0, 0.22), 0.8)
    return buf


VARIANTS = {
    # 窓に当たる雨（粒がはっきり）
    "window": dict(far=0.55, mid=0.75, near=1.0, drip=0.6, wet=0.22, rate_far=900, rate_mid=220, rate_near=7),
    # やわらかい雨（遠くの雨が中心、響き多め）
    "soft": dict(far=0.8, mid=0.5, near=0.0, drip=0.0, wet=0.32, rate_far=1300, rate_mid=160, rate_near=3),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--duration", type=float, default=3620)
    ap.add_argument("--chapters", type=float, nargs=4, default=[902, 902, 902, 914])
    ap.add_argument("--rain", type=float, nargs=4, default=[0.85, 0.5, 0.14, 0.26])
    ap.add_argument("--variant", default="soft", choices=list(VARIANTS))
    ap.add_argument("--train", type=float, default=0.75, help="走行音の大きさ（倍率）")
    ap.add_argument("--no-lulls", action="store_true")
    ap.add_argument("--no-bgm", action="store_true")
    ap.add_argument("--seed", type=int, default=3)
    a = ap.parse_args()
    V = VARIANTS[a.variant]
    rng = np.random.default_rng(a.seed)

    # 台本
    n_ctrl = int(a.duration * CTRL) + 2
    tc = np.arange(n_ctrl) / CTRL
    edges = np.cumsum([0] + list(a.chapters))
    base = np.zeros(n_ctrl)
    for i in range(4):
        w = np.clip((tc - edges[i] + 30) / 60, 0, 1) if i else np.ones(n_ctrl)
        w = w * (np.clip((edges[i + 1] - tc + 30) / 60, 0, 1) if i < 3 else 1)
        base += a.rain[i] * w
    sway = smooth_noise(rng, n_ctrl, [67, 131, 223], 0.5, 1.15)
    if a.no_lulls:
        lull, lulls = np.zeros(n_ctrl), []
    else:
        lull, lulls = lull_curve(rng, n_ctrl, a.duration)
    rain_c = base * sway * (1 - 0.85 * lull)
    rumble_c = smooth_noise(rng, n_ctrl, [53, 97, 181], 0.55, 1.0) * (1 - 0.62 * lull) * a.train
    fade = np.clip(tc / 6, 0, 1) * np.clip((a.duration - tc) / 10, 0, 1)
    bgm = []
    if not a.no_bgm:
        for j, (s, L) in enumerate(lulls):
            if j == 0 or j == len(lulls) - 1 or rng.random() < 0.55:
                bgm.append(s + 6.0)
    phrases = [phrase(i) for i in range(4)]

    # 音の部品（左右別々に状態を持つ）
    def chain():
        return dict(
            far=Filt(signal.butter(2, [280, 1500], "band", fs=SR, output="sos")),
            far_lp=Filt(signal.butter(2, 2200, "low", fs=SR, output="sos")),
            mid=[Filt(signal.tf2sos(*signal.iirpeak(f, rng.uniform(2.0, 4.0), fs=SR)))
                 for f in rng.uniform(700, 2500, 6)],
            rumble=Filt(signal.butter(2, 95, "low", fs=SR, output="sos")),
            rumble_hp=Filt(signal.butter(1, 28, "high", fs=SR, output="sos")),
            hum=Filt(signal.butter(2, [300, 600], "band", fs=SR, output="sos")),
            body=Filt(signal.butter(2, [120, 350], "band", fs=SR, output="sos")),
            air=Filt(signal.butter(2, [400, 1200], "band", fs=SR, output="sos")),
            tame=Filt(signal.butter(2, 7500, "low", fs=SR, output="sos")),
            near=Tail(), verb=Tail(),
        )
    chs = [chain(), chain()]
    ir = [make_ir(rng), make_ir(rng)]

    total = int(a.duration * SR)
    n = int(CHUNK * SR)
    w = wave.open(a.out, "wb")
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    pos = 0
    G = 0.5
    while pos < total:
        m = min(n, total - pos)
        t = (pos + np.arange(m)) / SR
        rc = np.interp(t, tc, rain_c)
        uc = np.interp(t, tc, rumble_c)
        fc = np.interp(t, tc, fade)
        out = []
        for side, C in enumerate(chs):
            # 遠くの雨
            far = C["far_lp"](C["far"](poisson_impulses(rng, V["rate_far"] * rc, 1.0))) * V["far"] * 0.9
            # 近くの雨（パラパラ）
            imp = poisson_impulses(rng, V["rate_mid"] * rc, 1.0)
            idx = rng.integers(0, 6, m)
            mid = np.zeros(m)
            for j, f in enumerate(C["mid"]):
                mid += f(np.where(idx == j, imp, 0.0))
            mid *= V["mid"] * 0.35
            # すぐそばの雨粒としずく（余韻は持ち越し）
            near = np.zeros(m + int(0.3 * SR))
            k = rng.poisson(V["rate_near"] * float(rc.mean()) * CHUNK / 2)
            for _ in range(k):
                i = int(rng.integers(0, m))
                b = bubble(rng, rng.uniform(1200, 3400), rng.uniform(0.1, 0.5) * V["near"] * min(1.0, rc[i] * 1.5),
                           rng.uniform(0.004, 0.011))
                near[i:i + len(b)] += b[: len(near) - i]
            kd = rng.poisson(0.18 * CHUNK / 2 * min(1.0, float(rc.mean()) * 2 + 0.2))
            for _ in range(kd):
                i = int(rng.integers(0, m))
                b = bubble(rng, rng.uniform(550, 1100), rng.uniform(0.25, 0.6) * V["drip"], rng.uniform(0.012, 0.025))
                near[i:i + len(b)] += b[: len(near) - i]
            near = C["near"].add(near, m)
            dry = far + mid + near
            wet = C["verb"].add(signal.oaconvolve(dry, ir[side]), m)
            rain = C["tame"](dry * (1 - V["wet"]) + wet * V["wet"] * 1.6)
            # 走行音
            rum = C["rumble_hp"](C["rumble"](rng.standard_normal(m))) * uc * 2.2
            hum = C["hum"](rng.standard_normal(m)) * uc * 0.05
            # 車体のゴーッ（スマホでも聞こえる帯域）と、風を切るかすかな音
            body = C["body"](rng.standard_normal(m)) * uc * 0.35
            air = C["air"](rng.standard_normal(m)) * uc * 0.06
            out.append(rain + rum + hum + body + air)
        L, R = out
        for kk, st in enumerate(bgm):
            ph = phrases[kk % 4]
            i0 = int(st * SR) - pos
            if i0 < m and i0 + len(ph) > 0:
                a0, b0 = max(0, i0), min(m, i0 + len(ph))
                seg = ph[a0 - i0:b0 - i0]
                L[a0:b0] += seg * 0.5
                R[a0:b0] += seg * 0.46
        st = np.stack([L, R], 1) * (G * fc)[:, None]
        w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
        pos += m
    w.close()
    print("lulls", [(round(s), round(L)) for s, L in lulls])
    print("bgm", [round(b) for b in bgm])


if __name__ == "__main__":
    main()
