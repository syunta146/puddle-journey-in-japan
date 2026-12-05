#!/usr/bin/env python3
"""横動画の映像を組み立てる（ffmpeg）。

仕組み：
- 各クリップ（8秒）の 0.5〜7.5秒 を使う（u=0..7）。
- 「芯」= u∈[D, 7-D] と、「つなぎ」= 前のクリップの最後D秒と次のクリップの最初D秒を xfade したもの、を別々に書き出す。
- 芯とつなぎを交互に並べて concat（再エンコードなし）すると、全部がクロスフェードでつながった長い映像になる。
- 章ごとにクリップの順番をランダムに決める（同じクリップを続けない、ぽちゃん入りは控えめ）。
- つなぎは「前→次」の組ごとに1回だけ書き出して使い回すので、1時間でもエンコードは十数分ぶん。

使い方:
  python3 lf_build.py --clips CLIPDIR --work WORKDIR --plan  # 並びを決めて表示
  python3 lf_build.py --clips CLIPDIR --work WORKDIR          # 書き出し → WORKDIR/video.mp4
クリップ名: c1A_1.mp4 のように「章・種類・テイク」。ぽちゃん入りは種類 C。最後の蒸発は c4C_*.mp4。
"""
import argparse
import json
import os
import random
import subprocess
import sys

D = 1.5          # クロスフェードの長さ（秒）
U = 7.0          # 使う長さ（秒）
HEAD = 0.5       # 頭で捨てる長さ
CORE = U - 2 * D
NET = CORE + D   # 1クリップあたりの正味の長さ（5.5秒）
VF = "scale=1920:1080:flags=lanczos,fps=24,setsar=1,format=yuv420p"
ENC = ["-c:v", "libx264", "-preset", "faster", "-crf", "25", "-pix_fmt", "yuv420p",
       "-profile:v", "high", "-level", "4.1", "-x264-params", "scenecut=0:open-gop=0",
       "-video_track_timescale", "24000", "-an"]


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.stderr.write(r.stderr[-2000:])
        raise SystemExit(f"ffmpeg failed: {' '.join(cmd[:8])}")


def plan(clips, chapter_secs, seed):
    """章ごとの並びを作る。"""
    rnd = random.Random(seed)
    order = []
    for ch in (1, 2, 3, 4):
        pool = sorted(k for k in clips if k.startswith(f"c{ch}") and not k.startswith("c4C"))
        n = round(chapter_secs[ch - 1] / NET)
        seq, last_c = [], -99
        for i in range(n):
            cands = [k for k in pool if not seq or k != seq[-1]]
            # 同じ種類（テイク違い）が続かないように、また直近2本と重ならないように
            recent = set(seq[-2:])
            c2 = [k for k in cands if k not in recent] or cands
            # ぽちゃん入り（C）は前回から20本（約2分）以上空ける
            c3 = [k for k in c2 if k[2] != "C" or i - last_c >= 20]
            if not c3:
                c3 = ([k for k in cands if k[2] != "C" and k not in recent]
                      or [k for k in cands if k[2] != "C"] or cands)
            k = rnd.choice(c3)
            if k[2] == "C":
                last_c = i
            seq.append(k)
        order += seq
    return order


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--chapters", type=float, nargs=4, default=[900, 900, 900, 900])
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--limit", type=float, default=0, help="先頭から指定秒数だけ作る（試し見用）")
    a = ap.parse_args()

    clips = {os.path.splitext(f)[0]: os.path.join(a.clips, f) for f in os.listdir(a.clips) if f.endswith(".mp4")}
    finale = sorted(k for k in clips if k.startswith("c4C"))
    order = plan(clips, a.chapters, a.seed)
    if a.limit:
        order = order[: int(a.limit / NET) + 1]
    total = len(order) * NET + (U - D if finale and not a.limit else 0)
    print(f"{len(order)} clips, about {total/60:.1f} min")
    if a.plan:
        print(" ".join(order))
        return

    os.makedirs(os.path.join(a.work, "pieces"), exist_ok=True)
    P = lambda name: os.path.abspath(os.path.join(a.work, "pieces", name + ".mp4"))

    def core(k, fade_in=False, fade_out=False):
        name = f"core_{k}" + ("_fi" if fade_in else "") + ("_fo" if fade_out else "")
        if not os.path.exists(P(name)):
            vf = VF + (",fade=t=in:st=0:d=2" if fade_in else "") + (f",fade=t=out:st=0.5:d={CORE-0.5}" if fade_out else "")
            run(["ffmpeg", "-y", "-ss", str(HEAD + D), "-t", str(CORE), "-i", clips[k], "-vf", vf, *ENC, P(name)])
        return name

    def join(k1, k2):
        name = f"join_{k1}__{k2}"
        if not os.path.exists(P(name)):
            fc = (f"[0:v]{VF}[a];[1:v]{VF}[b];[a][b]xfade=transition=fade:duration={D}:offset=0[v]")
            run(["ffmpeg", "-y", "-ss", str(HEAD + U - D), "-t", str(D), "-i", clips[k1],
                 "-ss", str(HEAD), "-t", str(D), "-i", clips[k2],
                 "-filter_complex", fc, "-map", "[v]", *ENC, P(name)])
        return name

    def tail_out(k):
        name = f"tail_{k}"
        if not os.path.exists(P(name)):
            dur = U - D
            vf = VF + f",fade=t=out:st={dur-4}:d=4"
            run(["ffmpeg", "-y", "-ss", str(HEAD + D), "-t", str(dur), "-i", clips[k], "-vf", vf, *ENC, P(name)])
        return name

    seq = []
    for i, k in enumerate(order):
        seq.append(core(k, fade_in=(i == 0), fade_out=(i == len(order) - 1 and not finale)))
        if i + 1 < len(order):
            seq.append(join(k, order[i + 1]))
        elif finale and not a.limit:
            z = finale[0]
            seq.append(join(k, z))
            seq.append(tail_out(z))
        if i % 50 == 0:
            print(f"  {i}/{len(order)}", flush=True)

    lst = os.path.join(a.work, "list.txt")
    with open(lst, "w") as f:
        for s in seq:
            f.write(f"file '{P(s)}'\n")
    out = os.path.join(a.work, "video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    json.dump({"order": order, "pieces": len(seq)}, open(os.path.join(a.work, "plan.json"), "w"))
    print("wrote", out)


if __name__ == "__main__":
    main()
