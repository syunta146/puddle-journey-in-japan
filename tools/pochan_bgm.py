"""
pochan_bgm.py — ぽちゃんシリーズ用の環境音楽ベッドを生成する。

外部の音楽生成サービスを使わずに、映像の尺にぴったり合ったBGMを作るためのもの。
numpy と標準ライブラリだけで動く（pip install numpy）。

使い方:
    python pochan_bgm.py out.wav --duration 24 --tunnel 7 9.8 --pause 13 17

設計（第1〜3話で決めた構成をそのまま実装している）:
  - 冒頭2.5秒は完全な無音
  - モチーフ（5音）を3回だけ鳴らす。規模だけ変えて旋律は変えない
      1回目: 小さく（エレピのみ）
      2回目: トンネルを抜けた瞬間に最大（エレピ＋パッド＋りん）
      3回目: 蒸発の場面で最も広い和音
  - トンネル区間はローパスでこもらせる
  - 静止の区間は完全な無音
  - 最後の3秒はフェードアウト
"""

import argparse
import wave
import numpy as np

SR = 44100
# ヨナ抜き音階（D）。旋律はこの5音だけを使う
SCALE = [293.66, 329.63, 392.00, 440.00, 587.33]   # D4 E4 G4 A4 D5
MOTIF = [(0.0, 2), (1.2, 1), (2.4, 4), (4.0, 0), (5.6, 3)]  # (拍位置, 音階index)


def env(n, attack, decay):
    """簡単なアタック／ディケイ包絡線"""
    a = int(SR * attack)
    e = np.ones(n)
    if a > 0:
        e[:a] = np.linspace(0, 1, a)
    e[a:] = np.exp(-np.linspace(0, decay, n - a))
    return e


def epiano(freq, dur, amp):
    """FM合成によるエレピ風の音"""
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    mod = np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 4) * 2.2
    y = np.sin(2 * np.pi * freq * t + mod)
    return y * env(len(t), 0.005, 5.0) * amp


def bell(freq, dur, amp):
    """りん（仏具の鈴）風の減衰音"""
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    y = (np.sin(2 * np.pi * freq * t)
         + 0.6 * np.sin(2 * np.pi * freq * 2.76 * t)
         + 0.3 * np.sin(2 * np.pi * freq * 5.4 * t))
    return y * env(len(t), 0.002, 7.0) * amp


def pad(freqs, dur, amp):
    """わずかにデチューンした正弦波を重ねた、ゆっくり立ち上がるパッド"""
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    y = np.zeros_like(t)
    for f in freqs:
        for d in (-0.4, 0.0, 0.4):          # デチューン
            y += np.sin(2 * np.pi * (f + d) * t + np.random.rand() * 6.28)
    y /= (len(freqs) * 3)
    a = int(SR * dur * 0.35)
    e = np.ones(len(t))
    e[:a] = np.linspace(0, 1, a)
    e[-a:] = np.linspace(1, 0, a)
    return y * e * amp


def lowpass(x, cutoff):
    """一次ローパス（トンネルのこもり用）"""
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x)
    prev = 0.0
    for i, v in enumerate(x):               # 短い区間にだけ使うので素朴な実装でよい
        prev = (1 - a) * v + a * prev
        y[i] = prev
    return y


def place(buf, sig, at):
    """buf の at 秒の位置に sig を加算する"""
    i = int(SR * at)
    n = min(len(sig), len(buf) - i)
    if n > 0:
        buf[i:i + n] += sig[:n]


def statement(buf, start, scale_amp, beat, with_pad, with_bell):
    """モチーフを1回鳴らす。scale_amp で規模（音量と厚み）を変える"""
    if with_bell:
        place(buf, bell(SCALE[4] * 2, 4.0, 0.16 * scale_amp), start)
    for pos, idx in MOTIF:
        place(buf, epiano(SCALE[idx], 3.5, 0.22 * scale_amp), start + pos * beat)
    if with_pad:
        chord = [SCALE[0] / 2, SCALE[2] / 2, SCALE[1]]
        place(buf, pad(chord, 6.0, 0.12 * scale_amp), start)


def build(duration, tunnel, pause, head_silence=2.5, beat=0.9):
    buf = np.zeros(int(SR * duration))

    # 1回目：小さく（冒頭の無音のあと）
    statement(buf, head_silence, 0.55, beat, with_pad=False, with_bell=True)

    # 2回目：トンネルを抜けた瞬間＝頂点
    statement(buf, tunnel[1], 1.0, beat, with_pad=True, with_bell=True)

    # 3回目：蒸発・上昇
    statement(buf, pause[1], 0.85, beat, with_pad=True, with_bell=True)

    # トンネル区間をこもらせる
    s, e = int(SR * tunnel[0]), int(SR * tunnel[1])
    buf[s:e] = lowpass(buf[s:e], 500) * 0.45

    # 静止の区間は完全な無音（前後に短いフェード）
    s, e = int(SR * pause[0]), int(SR * pause[1])
    f = int(SR * 0.4)
    buf[s - f:s] *= np.linspace(1, 0, f)
    buf[s:e] = 0.0

    # 冒頭の無音
    buf[:int(SR * head_silence)] = 0.0

    # 最後の3秒でフェードアウト
    f = int(SR * 3.0)
    buf[-f:] *= np.linspace(1, 0, f)

    # 正規化（映像の下に敷く前提でかなり小さめ）
    peak = np.max(np.abs(buf)) or 1.0
    return buf / peak * 0.5


def write_wav(path, mono):
    stereo = np.stack([mono, mono], axis=1)
    data = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--duration", type=float, default=24.0)
    p.add_argument("--tunnel", type=float, nargs=2, default=[7.0, 9.8],
                   help="トンネルの入口と出口（秒）")
    p.add_argument("--pause", type=float, nargs=2, default=[13.0, 17.0],
                   help="静止の区間＝無音にする範囲（秒）")
    a = p.parse_args()
    np.random.seed(0)
    write_wav(a.out, build(a.duration, a.tunnel, a.pause))
    print(f"wrote {a.out}  {a.duration}s  tunnel={a.tunnel}  pause={a.pause}")
