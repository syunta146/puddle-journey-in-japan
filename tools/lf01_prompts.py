#!/usr/bin/env python3
"""横動画1本目（新幹線の雨の窓から見る富士山）のプロンプト一式を作る。"""
import json

SETTING = ("Fixed camera inside a Japanese Shinkansen bullet train, looking straight out through one large side "
           "window that fills the whole 16:9 frame; only a thin, soft, dark edge of the window frame shows at the borders. "
           "The train runs smoothly at a constant speed, so the landscape slides steadily from right to left: nearby things "
           "(power poles, trees, fences) pass quickly and softly blurred, distant hills move slowly. The motion is continuous "
           "and even from the first frame to the last, with no events, no cuts and no other trains. Real-time speed.")

STYLE = ("STYLE: hand-painted Ghibli-style animation background art, gouache and watercolour, soft light, fully animated, "
         "full-bleed image filling the entire frame, calm and quiet.")

NEG = ("NEGATIVE: people, passengers, faces, eyes, mouth, character, creature, mascot, text, letters, signs, station name "
       "boards, logos, watermark, train interior, seats, tunnel, other trains, still image, slow motion, camera shake, "
       "zooming, cuts, paper border, frame, vignette, 3D render.")

POCHAN = ("ON THE GLASS, in the lower right part of the frame and fully inside it: one small transparent drop of water "
          "clinging to the outside of the window. It is a small flattened round bead pressed against the glass, no more "
          "than 6% of the frame height and only a little larger than the other raindrops. Its body is the same colour as "
          "the scenery seen through it - no white fill, no outline - visible only by a thin bright rim of light and the "
          "distortion behind it. TWO SMALL DARK SPECKS sit side by side in its upper part. It trembles in the wind and "
          "slowly slides a little sideways, leaving a short wet trail, but stays on the glass and keeps exactly the same size. "
          "NOT a sphere, NOT a glass ball, NOT a teardrop.")
POCHAN_NEG = " glass ball, glossy sphere, marble, teardrop shape, white body, opaque, growing larger, close-up of the drop."

RAIN = {
    1: "Steady rain: many raindrops cling to the glass and thin streaks run sideways and down across it. Grey overcast sky, soft diffuse light.",
    2: "Light rain that is easing: fewer raindrops on the glass, a few thin streaks running sideways. Pale silver-grey sky, a little brighter.",
    3: "The rain has just stopped: only scattered small drops remain on the glass, sparkling. The clouds are breaking apart, patches of blue sky and bright sunlight.",
    4: "Dusk: a few scattered raindrops on the glass catch the warm light. The sky glows orange and soft violet; the land is turning blue-grey.",
}

SCENES = {
    "1A": (1, "Outside: wide, flat golden-green rice fields in early autumn, scattered farmhouses with dark tiled roofs, "
              "small groves of trees, power lines dipping and rising rhythmically, low misty hills far away."),
    "1B": (1, "Outside: the edge of the rice fields close by, a small river with a grassy embankment, a narrow country road, "
              "a grove of tall dark cedar trees around a small shrine, rain mist hanging over the fields."),
    "1C": (1, "Outside: flat rice fields and a quiet village under the rain, misty hills far away."),
    "2A": (2, "Outside: gently rolling hills covered in neat, rounded rows of bright green tea bushes, thin mist lying in the "
              "valleys between them, a few farmhouses."),
    "2B": (2, "Outside: tea fields close by with rows of tall thin poles topped by small frost fans, a farmhouse with a dark "
              "tiled roof, wooded hills fading into mist behind."),
    "2C": (2, "Outside: green tea hills and a distant mountain range half hidden in soft cloud."),
    "3A": (3, "Outside: the perfect cone of Mount Fuji with a light dusting of first snow rises huge above a small town and "
              "golden rice fields; clouds are drifting away from its slopes."),
    "3B": (3, "Outside: a very wide, pale river with white gravel banks in the foreground, and beyond it Mount Fuji with a "
              "light dusting of first snow under a clearing sky."),
    "3C": (3, "Outside: Mount Fuji with first snow above golden rice fields, and a faint rainbow arching in the clearing sky."),
    "4A": (4, "Outside: the dark silhouette of Mount Fuji against an orange and violet evening sky, darkening rice fields, "
              "the first warm lights in farmhouse windows."),
    "4B": (4, "Outside: a small town at dusk, rows of low houses with warm glowing windows, streetlights coming on, power "
              "lines dark against the glowing sky."),
    "4C": (4, "Outside: fields and the silhouette of Mount Fuji fading into the evening sky. The small drop on the glass is "
              "slowly evaporating in the last warm light: it grows thinner and smaller until only a faint wet outline remains, "
              "and its two small dark specks rise softly away and dissolve."),
}


def build(key):
    ch, scene = SCENES[key]
    parts = [SETTING, RAIN[ch], scene]
    neg = NEG
    if key.endswith("C"):
        parts.append(POCHAN if key != "4C" else POCHAN.replace("It trembles in the wind and slowly slides a little sideways, leaving a short wet trail, but stays on the glass and keeps exactly the same size. ", ""))
        neg = NEG[:-1] + "," + POCHAN_NEG
    parts += [STYLE, neg]
    return " ".join(parts)


if __name__ == "__main__":
    out = {k: build(k) for k in SCENES}
    json.dump(out, open("lf01_prompts.json", "w"), ensure_ascii=False, indent=1)
    for k, v in out.items():
        print(k, len(v))
