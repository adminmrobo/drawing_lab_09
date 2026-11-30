# -*- coding: utf-8 -*-
"""Genspark 그림 요청 꾸러미(docs/image_requests) 생성 — 09 헤어 캐스팅 편. python3 build/make_requests.py
페이지의 A·B 프롬프트도 여기서 가져간다(이 파일이 원본).
그림 하나 = PROMPTS[키] = (파일 이름, 페이지, 쓰는 곳, 그림 설명, 프롬프트, 화풍)"""
import os, csv, sys, zipfile
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "docs", "image_requests")

PIX = "Art style (required, always): 16-bit RPG style pixel art with clearly visible square pixels, limited palette, bold dark outline, 2–3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look.\nMatch the characters' proportions and colors of the attached reference images exactly, drawn in this same pixel-art style.\nBright daytime laboratory mood, soft natural sunlight through large windows, clean white walls, light lavender, mint and pink accents."
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, natural adult proportions.\nMatch the attached reference images exactly (face shape, hair color, accessories). All characters are adults in their twenties (the Professor is an adult man in his thirties); modest outfits exactly as described (bare shoulders are acceptable, nothing more revealing)."
END = "No text, no letters, no numbers, no logos, no watermark, no speech bubbles, no revealing clothing, not childlike, adult proportions, no school uniform, not resembling any famous anime character."
ENDC = "No text, no letters, no numbers, no logos, no weapons, no alcohol, no blood, no real brands."
SAFE = "Composition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); bottom-left corner plain and bright."
CH = {
 "haru": "Haru (adult lab assistant in her twenties, pink hair with EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, big blue eyes)",
 "sia": "Sia (adult intern in her twenties, jet-black hair, no hair accessories, gray eyes, small silver earrings)",
 "moa": "Moa (adult intern in her twenties, ash-beige hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)",
 "doctor": "the Professor (adult male scientist in his thirties, dark charcoal spiky hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, small tank treads)",
 "extras": "three adult background extras in their twenties dressed as plain market shoppers (muted sweaters and coats), ordinary faces",
}
OUT = {"haru": "lavender hoodie with white drawstrings under an open white lab coat",
       "sia": "charcoal long-sleeved dress with a gray bow at the collar",
       "moa": "camel knit cardigan over a white blouse",
       "doctor": "white lab coat over a black vest, white shirt and black tie"}
MARK = {"haru": "Keep her identity marks exactly: TWO round buns on top, ONE navy streak in the center of the bangs, pink hair color.",
        "moa": "Keep her identity marks exactly: white frilled headband, white ribbon over her LEFT ear, ash-beige hair color.",
        "sia": "Keep her identity marks exactly: jet-black hair color, no hair accessories."}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"],
        "doctor": ["doctor_sheet.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"], "extras": []}
PAGE = {0: "index.html", 1: "01_audition.html", 2: "02_hero.html", 3: "03_villain.html", 4: "04_darkening.html", 5: "05_ai_director.html", 6: "06_failure_lab.html", 7: "practice/index.html"}

def hair(v):
    """헤어 좌표 (길이, 묶음, 정돈, 대칭, 실루엣) → 영어 문장"""
    L, T, N, S, P = v
    a = "short (above the ears)" if L < 0.25 else "chin-to-shoulder length" if L < 0.5 else "shoulder-to-chest length" if L < 0.75 else "long (to the waist)"
    b = "worn loose" if T < 0.2 else "mostly loose with a small tied section" if T < 0.4 else "half-up (upper part tied, lower part loose)" if T < 0.65 else "mostly tied up" if T < 0.85 else "fully tied up"
    c = "messy with many flyaway strands" if N < 0.3 else "slightly tousled" if N < 0.6 else "neat" if N < 0.85 else "very neat and sleek"
    d = "clearly asymmetric (side-swept parting, one side longer)" if S < 0.3 else "slightly asymmetric" if S < 0.7 else "symmetric"
    e = "rounded, soft silhouette" if P < 0.3 else "silhouette between rounded and pointed" if P < 0.6 else "spiky, sharp-edged silhouette"
    return f"Hairstyle: {a}, {b}, {c}, {d}, {e}."

HERO = (0.4, 1, 0.8, 1.0, 0.2); VOPP = (0.6, 0, 0.2, 0, 0.8); VMIR = (0.4, 1, 0.2, 0, 0.8); RIVAL = (0.9, 1, 0.9, 1.0, 0.1)
HARU0 = (0.8, 0.5, 0.7, 1.0, 0.3); BOB = (0.35, 0, 0.9, 1.0, 0.1)
lerp = lambda a, b, t: tuple(round(x + (y - x) * t, 3) for x, y in zip(a, b))

def who(k, v=None, outfit=None, mark=True):
    s = CH[k] + (", wearing " + (outfit or OUT[k]) if k in OUT else "")
    if v is not None:
        s += ". " + hair(v)
    if mark and k in MARK:
        s += " " + MARK[k]
    return s

PROMPTS, CONV_OF, ATTACH_OF, WHO_OF = {}, {}, {}, {}
def add(key, no, part, alt, prompt, style, chars):
    PROMPTS[key] = (key + ".webp", PAGE[no], part, alt, prompt, style)
    WHO_OF[key] = chars

def cover(key, no, alt, scene, chars, mood):
    p = f"Website top cover illustration, wide 16:9.\n{PIX}\nScene: {scene}\nCharacters:\n  " + ";\n  ".join(who(c) for c in chars) + f".\n{SAFE}\nMood: {mood}\n{ENDC}"
    add(key, no, f"{no}부 표지" if no else "목차 표지", alt, p, "pixel", chars)

def pic(key, no, part, alt, ratio, layout, people, chars, extra="", bg="Plain off-white studio background, soft even front light."):
    head = "Illustration, wide 16:9." if ratio == "16:9" else "Illustration, vertical 2:3."
    lines = [f"Person {i}: {p}" if len(people) > 1 else f"Character: {p}" for i, p in enumerate(people, 1)]
    p = f"{head}\n{ANI}\n{layout}\n" + "\n".join(lines) + (f"\n{extra}" if extra else "") + f"\n{bg}\n{END}"
    add(key, no, part, alt, p, "anime", chars)

def bmake(key, no, part, alt, base_key, change, chars):
    """B 문장: A와 같은 그림을 바탕으로 한 가지만 바꾼다(새 대화라면 A 전체 + Change only 줄)."""
    p = PROMPTS[base_key][4].replace("\n" + END, "") + f"\nSame image. Change only: {change} Keep the same framing.\n{END}"
    add(key, no, part, alt, p, "anime", chars)

ROW = "Layout: {n} bust portraits side by side in one row, identical framing, lighting and expression, thin light-gray borders."
BUST = "Layout: one bust portrait (head and shoulders), three-quarter view."
UPPER = "Layout: one upper-body portrait (head to waist), three-quarter view."

# ---------------- 표지 8장 (픽셀)
cover("cover_index", 0, "연구실 촬영장 · 카메라·조명 앞에 선 하루·시아·모아와 감독 의자의 박사, 카메라를 든 주판봇, 가발 받침대 옆의 초파리 — 픽셀풍 표지",
      "a bright laboratory turned into a small drama film set: a director's chair, a camera on a tripod, soft-box lights, a row of wig stands with different hairstyles; the cast stands in front of the camera", ["doctor", "haru", "sia", "moa", "bot", "fly"], "cheerful first day of shooting")
cover("cover_01", 1, "연구실 오디션장 · 카메라 앞에 선 하루·시아·모아와 점수판을 든 초파리 — 픽셀풍 표지",
      "an audition corner in the laboratory: three actresses stand in a row in front of a camera; the fruit fly holds up a small blank score board; a measuring tape on the floor", ["haru", "sia", "moa", "fly", "bot"], "curious, fresh")
cover("cover_02", 2, "연구실 시장 세트 · 엑스트라 세 명 사이를 걷는 주인공 하루와 카메라를 든 주판봇 — 픽셀풍 표지",
      "a small market street set built inside the bright laboratory (fruit boxes, awnings); three background extras with plain loose hair; the heroine Haru with two neat buns walks through the middle; AbaBot films", ["haru", "extras", "bot", "doctor"], "lively, the heroine stands out")
cover("cover_03", 3, "연구실 무대 · 마주 선 주인공 하루와 빌런 분장의 모아, 그 사이의 초파리 — 픽셀풍 표지",
      "a stage in the laboratory split by a soft light line; on the left Haru (two neat buns, smiling), on the right Moa in villain styling (messy, asymmetric, spiky hair) with a playful smirk; the fruit fly floats between them holding blank cards", ["haru", "moa", "fly", "sia"], "dramatic but bright and playful")
cover("cover_04", 4, "연구실 분장실 · 거울 앞의 하루와 다섯 개의 가발 받침대, 초파리 — 픽셀풍 표지",
      "a makeup room with a large mirror and light bulbs; five wig stands in a row change step by step from neat buns to a messy spiky style; Haru sits in front of the mirror; the fruit fly adjusts a wig", ["haru", "fly", "bot"], "focused, a little mysterious")
cover("cover_05", 5, "연구실 편집실 · AI 캐스팅 디렉터 화면 앞에 모인 연구원들 — 픽셀풍 표지",
      "an editing room with a large monitor showing blank cards sorted into two groups (no readable text); the cast gathers around; AbaBot points at the screen", ["doctor", "haru", "sia", "moa", "bot", "fly"], "thoughtful, discovery")
cover("cover_06", 6, "연구실 편집실 벽의 실패 컷 앞에서 확대경을 든 초파리와 머리를 긁는 주판봇 — 픽셀풍 표지",
      "a wall covered with printed film stills (blank pictures, no text), some circled in red; the fruit fly inspects them with a magnifying glass; AbaBot scratches its head", ["fly", "bot", "doctor"], "funny, problem solving")
cover("cover_07", 7, "연구실 촬영장 연습대 · 직접 캐스팅해 보는 실전 연습장 — 픽셀풍 표지",
      "a practice desk on the film set with sliders and wig stands; Haru and the Professor test hairstyles together; the fruit fly cheers", ["haru", "doctor", "fly"], "hands-on, encouraging")

# ---------------- 본문 그림 (1~5부 · 단계마다 1장)
def body(no, i, key, alt, ratio, layout, people, chars, extra="", bg=None):
    pic(key, no, f"{no}부 {i}단계 본문", alt, ratio, layout, people, chars, extra, bg or "Plain off-white studio background, soft even front light.")

from content_a import P1, P2, P3
from content_b import P4, P5
ALT_OF = {s["img"][0]: s["img"][1] for P in (P1, P2, P3, P4, P5) for s in P["steps"] if s.get("img")}
H5 = [(0.2, 0.5, 0.7, 1.0, 0.3), (0.8, 1.0, 0.7, 1.0, 0.3), (0.8, 0.5, 0.2, 1.0, 0.3), (0.8, 0.5, 0.7, 0.2, 0.3), (0.8, 0.5, 0.7, 1.0, 0.8)]
body(1, 1, "s1_1_axes", ALT_OF["s1_1_axes"], "16:9", ROW.format(n=5), [who("haru", v) for v in H5], ["haru"],
     "Each panel changes ONLY one hair axis from Haru's usual hair: 1 shorter, 2 fully tied, 3 messy, 4 asymmetric, 5 spiky silhouette. Same face, same calm smile, same outfit.")
body(1, 2, "s1_2_dist", ALT_OF["s1_2_dist"], "16:9", "Layout: two adults standing side by side at an audition, full upper body, a measuring tape lies on the floor between them.", [who("haru", HARU0), who("sia", (0.9, 0, 0.9, 1.0, 0.1))], ["haru", "sia"],
     bg="Bright laboratory audition corner, white walls, soft daylight.")
body(1, 3, "s1_3_back", ALT_OF["s1_3_back"], "16:9", "Layout: one bust portrait facing the viewer, with a round inset circle in the lower right showing the SAME hairstyle from behind.", [who("moa", (0.9, 1, 0.9, 0.9, 0.2))], ["moa"])
body(1, 4, "s1_4_mark", ALT_OF["s1_4_mark"], "16:9", ROW.format(n=3), [who("haru", HARU0), who("haru", BOB), who("haru", BOB, mark=False) + " In this panel the two buns and the navy streak are missing, plain light pink hair."], ["haru"])
body(2, 1, "s2_1_crowd", ALT_OF["s2_1_crowd"], "16:9", "Layout: three adults standing in a row, upper body.", [CH["extras"] + "; hair: one short, one medium, one long, all loose, muted brown and gray colors"], ["extras"], bg="Simple market street set inside a bright studio.")
body(2, 2, "s2_2_spot", ALT_OF["s2_2_spot"], "16:9", "Layout: market scene, the heroine walks in the middle between three background extras.", [who("haru", HERO), CH["extras"] + " with plain loose hair"], ["haru", "extras"], bg="Simple market street set inside a bright studio, daylight.")
body(2, 3, "s2_3_std", ALT_OF["s2_3_std"], "16:9", "Layout: two market scenes side by side. Left: extras with very different hair lengths, the heroine has long loose hair and blends in. Right: all extras wear loose hair, the heroine wears two neat tied buns and stands out.", [who("haru", HERO)], ["haru", "extras"])
body(2, 4, "s2_4_silhouette", ALT_OF["s2_4_silhouette"], "16:9", "Layout: two rows. Top row: four solid black silhouettes (three extras and Haru) side by side on white. Bottom row: the same four people in color. Same pose and size for all.", [who("haru", HERO), CH["extras"]], ["haru", "extras"])
body(3, 1, "s3_1_opposite", ALT_OF["s3_1_opposite"], "16:9", "Layout: two adults facing each other on a small stage, upper body.", [who("haru", HERO) + " Friendly smile.", who("moa", VOPP) + " Confident smirk (playful villain role)."], ["haru", "moa"], bg="Bright laboratory stage, soft spotlight.")
body(3, 2, "s3_2_mirror", ALT_OF["s3_2_mirror"], "16:9", "Layout: two bust portraits side by side, same framing.", [who("haru", HERO), who("moa", VMIR) + " Her hair is tied in two buns like the heroine, but messy and asymmetric."], ["haru", "moa"])
body(3, 3, "s3_3_weight", ALT_OF["s3_3_weight"], "16:9", "Layout: wide far shot, two small figures on a hill facing each other, backlit.", [who("haru", HERO), who("moa", VMIR)], ["haru", "moa"], "Their outlines differ clearly: two round buns versus a spiky asymmetric outline.", bg="Sunset hill set, backlight, the figures are almost silhouettes.")
body(3, 4, "s3_4_rival", ALT_OF["s3_4_rival"], "16:9", "Layout: three adults standing side by side, upper body, cast photo.", [who("sia", RIVAL), who("haru", HERO), who("moa", VMIR)], ["sia", "haru", "moa"], bg="Bright laboratory film set, white background.")
body(4, 1, "s4_1_lerp", ALT_OF["s4_1_lerp"], "16:9", ROW.format(n=5), [who("haru", lerp(HERO, VOPP, t)) for t in (0, 0.25, 0.5, 0.75, 1)], ["haru"], "The five panels change step by step from the heroine's hair to the villain's hair. Same face; the expression slowly cools.")
body(4, 2, "s4_2_nearest", ALT_OF["s4_2_nearest"], "16:9", "Layout: makeup room scene.", [who("haru", HERO), CH["fly"] + " holding a half-up wig"], ["haru", "fly"], bg="Makeup room with a large mirror and several wig stands.")
body(4, 3, "s4_3_steps", ALT_OF["s4_3_steps"], "16:9", "Layout: storyboard with five panels in a row; panel 4 is drawn larger and shows the hair coming loose in the wind.", [who("haru", lerp(HERO, VOPP, 0.5))], ["haru"], "Clean storyboard look, light pencil and flat tones, no text.")
body(4, 4, "s4_4_fixed", ALT_OF["s4_4_fixed"], "2:3", BUST, [who("haru", VOPP) + " Cold expression."], ["haru"])
body(5, 1, "s5_1_kmeans", ALT_OF["s5_1_kmeans"], "16:9", "Layout: editing room desk seen from above at an angle, seven blank picture cards sorted into two groups.", [CH["bot"] + " tilting its head", who("haru", HERO), who("sia", RIVAL)], ["bot", "haru", "sia"], bg="Editing room with monitors, bright.")
body(5, 2, "s5_2_embed", ALT_OF["s5_2_embed"], "16:9", "Layout: two monitors side by side showing rows of blank cards; one card is in a different position on the right monitor.", [who("sia", RIVAL) + " Surprised expression, looking at the screen."], ["sia"], bg="Editing room, bright.")
body(5, 3, "s5_3_sheet", ALT_OF["s5_3_sheet"], "2:3", "Layout: 3 by 3 grid of bust portraits, identical framing; each portrait has a small round inset showing the back of the head.", [who("haru", HERO)], ["haru"],
     "Change ONLY how much the hair is tied, from fully loose (top-left) to fully tied (bottom-right), in even steps. Keep face, outfit, calm smile, identity marks.")
body(5, 4, "s5_4_prob", ALT_OF["s5_4_prob"], "16:9", "Layout: a 3 by 3 hairstyle sheet pinned on a board, two of the nine pictures circled in red; the fruit fly checks them with a magnifying glass.", [who("haru", HERO), CH["fly"]], ["haru", "fly"], "In one circled picture only one bun is drawn, in the other the expression is different.")

# ---------------- 직접 만들기 A·B (1~6부, 2개씩)
pic("m1_1a", 1, "1부 직접 만들기 1 A", "하루의 평소 머리 — 번 두 개로 위쪽만 묶고 나머지는 풀어 내린 반묶음", "2:3", BUST, [who("haru", HARU0)], ["haru"])
bmake("m1_1b", 1, "1부 직접 만들기 1 B", "같은 하루에서 묶음만 끝까지 — 남은 머리까지 모두 번 쪽으로 단단히 묶은 머리", "m1_1a", "all of the remaining loose hair is now tied up too (fully tied). Length, neatness, symmetry and silhouette stay the same.", ["haru"])
pic("m1_2a", 1, "1부 직접 만들기 2 A", "턱 길이 보브를 한 하루 — 번 두 개·앞머리 남색 줄·분홍 머리는 그대로", "2:3", BUST, [who("haru", BOB)], ["haru"])
add("m1_2b", 1, "1부 직접 만들기 2 B", "표지 줄 없이 '하루, 턱 길이 보브'만 적어 만든 그림",
    "Illustration, vertical 2:3.\n" + ANI + "\n" + BUST + "\nCharacter: Haru, wearing " + OUT["haru"] + ". " + hair(BOB) + "\nPlain off-white studio background, soft even front light.\n" + END, "anime", ["haru"])
pic("m2_1a", 2, "2부 직접 만들기 1 A", "시장 장면 — 풀린 머리의 엑스트라 세 명 사이에서 양쪽 번으로 묶은 하루가 바로 보인다", "16:9", "Layout: market scene, the heroine walks in the middle between three background extras.", [who("haru", HERO), CH["extras"] + " with plain loose hair, no buns, no ponytails"], ["haru", "extras"], bg="Simple market street set inside a bright studio, daylight.")
bmake("m2_1b", 2, "2부 직접 만들기 1 B", "같은 시장 장면에서 엑스트라들도 번으로 머리를 묶어 하루가 묻힌 그림", "m2_1a", "the three extras also wear their hair tied up in buns, similar to the heroine.", ["haru", "extras"])
pic("m2_2a", 2, "2부 직접 만들기 2 A", "실루엣 테스트 — 엑스트라 세 명과 하루를 같은 포즈의 검은 그림자로 나란히", "16:9", "Layout: four solid black silhouettes side by side on white, same pose and size (three extras and Haru).", [who("haru", HERO), CH["extras"]], ["haru", "extras"])
bmake("m2_2b", 2, "2부 직접 만들기 2 B", "같은 실루엣 테스트에서 하루의 머리만 뾰족한 실루엣으로", "m2_2a", "only the heroine's hair outline becomes spiky and sharp-edged.", ["haru", "extras"])
pic("m3_1a", 3, "3부 직접 만들기 1 A", "거울형 빌런 모아 — 하루처럼 번 두 개로 묶었지만 흐트러지고 비대칭이며 끝이 뾰족한 머리", "2:3", UPPER, [who("moa", VMIR) + " Playful villain smirk."], ["moa"])
bmake("m3_1b", 3, "3부 직접 만들기 1 B", "모든 축을 뒤집은 정반대형 빌런 모아 — 풀어 헤친 비대칭의 뾰족한 머리", "m3_1a", "the hair is also no longer tied: all hair worn loose, shoulder length (opposite of the heroine on every axis).", ["moa"])
pic("m3_2a", 3, "3부 직접 만들기 2 A", "주인공 하루와 라이벌 시아 — 시아는 단정한 하이 포니테일", "16:9", "Layout: two adults side by side, upper body.", [who("haru", HERO), who("sia", RIVAL)], ["haru", "sia"])
bmake("m3_2b", 3, "3부 직접 만들기 2 B", "같은 그림에서 시아도 하루와 같은 양쪽 번 머리를 해 두 사람이 헷갈리는 그림", "m3_2a", "Sia's hair becomes chin length tied in two round buns, the same style as Haru (keep her black hair).", ["haru", "sia"])
pic("m4_1a", 4, "4부 직접 만들기 1 A", "흑화 다섯 컷 — 컷마다 축 값을 적어 고르게 변하는 하루", "16:9", ROW.format(n=5), [who("haru", lerp(HERO, VOPP, t)) for t in (0, 0.25, 0.5, 0.75, 1)], ["haru"])
add("m4_1b", 4, "4부 직접 만들기 1 B", "'서서히 흑화하는 다섯 컷'이라고만 적은 하루",
    "Illustration, wide 16:9.\n" + ANI + "\n" + ROW.format(n=5) + "\nCharacter: " + who("haru") + "\nFive panels: Haru gradually turns into a villain.\nPlain off-white studio background, soft even front light.\n" + END, "anime", ["haru"])
pic("m4_2a", 4, "4부 직접 만들기 2 A", "흑화한 하루 — 풀린 흐트러진 머리에 번 두 개·남색 줄·분홍 머리는 그대로", "2:3", BUST, [who("haru", VOPP) + " Cold expression."], ["haru"])
bmake("m4_2b", 4, "4부 직접 만들기 2 B", "같은 흑화 하루에서 머리색만 검게 바꾼 그림", "m4_2a", "the hair color becomes black like a typical villain (the hairstyle stays the same).", ["haru"])
pic("m5_1a", 5, "5부 직접 만들기 1 A", "하루의 헤어 시트 아홉 장 — 고정 문장을 넣고 묶음만 바꾼 시트", "2:3", "Layout: 3 by 3 grid of bust portraits, identical framing; each portrait has a small round inset showing the back of the head.", [who("haru", HERO)], ["haru"],
    "Keep exactly the same: face, outfit, calm smile, lighting, framing. Change ONLY how much the hair is tied, from fully loose (top-left) to fully tied (bottom-right), in even steps.")
add("m5_1b", 5, "5부 직접 만들기 1 B", "고정 문장 없이 '하루, 다양한 헤어 아홉 가지 시트'로 만든 그림",
    "Illustration, vertical 2:3.\n" + ANI + "\nLayout: 3 by 3 grid of bust portraits.\nCharacter: " + who("haru") + "\nNine different hairstyles.\nPlain off-white background.\n" + END, "anime", ["haru"])
pic("m5_2a", 5, "5부 직접 만들기 2 A", "세 배역의 헤어를 같은 회색으로 칠해 모양만 비교한 그림", "16:9", "Layout: three bust portraits side by side, same framing; all hair painted the same neutral gray so only the hairstyle shapes are compared.", [who("haru", HERO, mark=False), who("sia", RIVAL, mark=False), who("moa", VMIR, mark=False)], ["haru", "sia", "moa"])
bmake("m5_2b", 5, "5부 직접 만들기 2 B", "같은 그림에서 머리색을 원래대로 둔 비교", "m5_2a", "each character keeps her original hair color (pink, black, ash-beige).", ["haru", "sia", "moa"])
pic("m6_1a", 6, "6부 직접 만들기 1 A", "고치는 조각(표지 줄)을 넣은 흑화 하루", "2:3", BUST, [who("haru", VOPP) + " Cold expression."], ["haru"])
add("m6_1b", 6, "6부 직접 만들기 1 B", "실패 요청 그대로 — 표지 줄 없이 빌런 헤어만 적은 하루",
    "Illustration, vertical 2:3.\n" + ANI + "\n" + BUST + "\nCharacter: Haru, wearing " + OUT["haru"] + ". " + hair(VOPP) + " Cold expression.\nPlain off-white studio background, soft even front light.\n" + END, "anime", ["haru"])
pic("m6_2a", 6, "6부 직접 만들기 2 A", "역광 원경 — 둥근 번 두 개와 뾰족한 머리의 실루엣으로 구별되는 두 사람", "16:9", "Layout: wide far shot, two small figures facing each other, backlit.", [who("haru", HERO), who("moa", VMIR)], ["haru", "moa"], "The heroine's outline shows two round buns; the villain's outline is spiky and asymmetric.", bg="Sunset hill set, strong backlight.")
add("m6_2b", 6, "6부 직접 만들기 2 B", "실패 요청 그대로 — 실루엣을 적지 않은 역광 원경",
    "Illustration, wide 16:9.\n" + ANI + "\nLayout: wide far shot, two small figures facing each other, backlit.\nPerson 1: Haru.\nPerson 2: Moa.\nSunset hill set, strong backlight.\n" + END, "anime", ["haru", "moa"])

# ---------------- 실패 그림 8장 (6부)
from content_b import FAILS
FPROMPT = {
 "f1_front": ("16:9", ROW.format(n=2), [who("moa", (0.9, 1, 0.9, 0.9, 0.2)), who("moa", (0.9, 0, 1.0, 1.0, 0.1))], "Both portraits are seen exactly from the front, so the ponytail hides behind the head."),
 "f2_reverse": ("2:3", BUST, [who("moa", (0.6, 0, 0.9, 0, 0.8)) + " Playful villain smirk."], ""),
 "f3_mark": ("2:3", BUST, [CH["haru"].split(" (")[0] + ", wearing " + OUT["haru"] + ". " + hair(VOPP) + " The two buns and the navy streak are missing. Cold expression."], ""),
 "f4_face": ("2:3", BUST, [who("haru", VOPP) + " Angry frown."], ""),
 "f5_extra": ("16:9", "Layout: market scene, the heroine walks between three extras; one extra has a striking spiky asymmetric hairstyle and draws the eye.", [who("haru", HERO), CH["extras"]], ""),
 "f6_far": ("16:9", "Layout: two adults facing each other, upper body; they look like they come from different art styles.", [who("haru", HERO), CH["moa"].split(" (")[0] + " with jet-black spiky asymmetric loose hair, villain look"], ""),
 "f7_shadow": ("16:9", "Layout: wide far shot, two small backlit figures with identical rounded hair silhouettes.", [who("haru", HERO), who("moa", VMIR)], ""),
 "f8_sheet": ("2:3", "Layout: 3 by 3 grid of bust portraits.", ["Haru with nine different hairstyles; face, outfit and expression also change from picture to picture"], ""),
}
for f in FAILS:
    r, lay, ppl, ex = FPROMPT[f["key"]]
    pic(f["key"], 6, "6부 " + f["title"].split(" · ")[0], f["alt"], r, lay, ppl, ["haru", "moa"], ex)

# ---------------- 대화(요청문 파일) 묶기
GROUPS = [("01_표지_1", ["cover_index", "cover_01", "cover_02", "cover_03"]), ("02_표지_2", ["cover_04", "cover_05", "cover_06", "cover_07"])]
for no, P in zip(range(1, 6), (P1, P2, P3, P4, P5)):
    GROUPS.append((f"{no+2:02d}_{no}부_본문", [s["img"][0] for s in P["steps"] if s.get("img")]))
for no in range(1, 7):
    GROUPS.append((f"{no+7:02d}_{no}부_직접만들기", [f"m{no}_1a", f"m{no}_1b", f"m{no}_2a", f"m{no}_2b"]))
GROUPS.append(("14_6부_실패_1", [f["key"] for f in FAILS[:4]]))
GROUPS.append(("15_6부_실패_2", [f["key"] for f in FAILS[4:]]))
for g, keys in GROUPS:
    att = []
    for k in keys:
        CONV_OF[k] = g
        for c in WHO_OF[k]:
            for r in REFS.get(c, []):
                if r not in att:
                    att.append(r)
        if PROMPTS[k][5] == "pixel" and "pixel_style_ref_prev_cover.png" not in att:
            att.append("pixel_style_ref_prev_cover.png")
    ATTACH_OF[g] = ", ".join(att) if att else "(첨부 없음)"

SIZE = {"pixel": "1600×900", "anime16": "1200×675", "anime23": "600×900"}
if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    rows = []
    for g, keys in GROUPS:
        txt = [f"# 구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편 — 그림 요청 {g}", f"첨부할 참고 그림: {ATTACH_OF[g]}", "한 대화에서 아래 그림을 차례로 하나씩 만들어 주세요. 그림마다 파일 이름을 지켜 주세요.", ""]
        for k in keys:
            fn, page, part, alt, pr, st = PROMPTS[k]
            sz = SIZE["pixel"] if st == "pixel" else (SIZE["anime16"] if "16:9" in pr.split("\n")[0] else SIZE["anime23"])
            txt += [f"## {fn}  ({part} · {page} · 최종 {sz} WebP)", f"설명: {alt}", "", pr, ""]
            rows.append([fn, page, part, st, sz, alt, g])
        open(os.path.join(D, g + ".txt"), "w").write("\n".join(txt))
    with open(os.path.join(ROOT, "checklist.csv"), "w", newline="") as fo:
        w = csv.writer(fo); w.writerow(["파일", "페이지", "쓰는 곳", "화풍", "크기", "설명", "요청문"]); w.writerows(rows)
    zp = os.path.join(ROOT, "docs", f"구조먼저그리기연구실_09_헤어캐스팅편_그림요청_전체{len(rows)}장.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for g, _ in GROUPS:
            z.write(os.path.join(D, g + ".txt"), f"image_requests/{g}.txt")
        z.write(os.path.join(ROOT, "checklist.csv"), "checklist.csv")
        for r in sorted({x for v in REFS.values() for x in v} | {"pixel_style_ref_prev_cover.png"}):
            z.write(os.path.join(ROOT, "assets", "refs", r), "refs/" + r)
    print("requests", len(rows), "images in", len(GROUPS), "files →", os.path.basename(zp))
