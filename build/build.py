# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편 — 페이지 빌드.
python3 build/build.py 로 index.html, 01~06 페이지, practice/index.html 을 다시 만든다.
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6
from content_make import MAKE
from make_requests import PROMPTS, CONV_OF, ATTACH_OF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "v1.0"
DATE = "2026-12-01"
SITE = "https://adminmrobo.github.io/drawing_lab_09/"
EXPR_SITE = "https://adminmrobo.github.io/drawing_lab_06/"
UNSUP_SITE = "https://adminmrobo.github.io/drawing_lab_07/"
INT_SITE = "https://adminmrobo.github.io/drawing_lab_08/"
FIRST_SITE = "https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"
REPO = "https://github.com/adminmrobo/drawing_lab_09"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
SERIES = "구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편"
E = html.escape
PARTS = [P1, P2, P3, P4, P5, P6]
from img_notes import ACTUAL, RESULT
ALT = dict(ACTUAL)

CH = {
 "doctor": ("박사", "감독 · 해설. 배역의 연출 의도를 정하고 결과를 해석한다. 짙은 머리의 흰 줄, 굵은 눈썹, 청록 사각 안경"),
 "haru": ("조수 하루", "배우 · 주인공 역(흑화 장면 포함) + 수식 상자 담당. 정수리 번 2개와 앞머리 가운데 남색 줄"),
 "sia": ("시아", "배우 · 라이벌 역. 흑발, 머리 장식 없음"),
 "moa": ("모아", "배우 · 빌런 역(반전 캐스팅). 흰 프릴 머리띠와 왼쪽 귀 위 흰 리본"),
 "jupanbot": ("주판봇", "촬영기사. 숫자를 서둘러 하나로 정하다 화면에서 틀린다 — 흔한 실수 담당"),
 "fruitfly": ("초파리 연구원", "분장 감독. 축을 하나씩 바꿔 보며 원인을 찾는다. \"이걸 움직여 봐\""),
 "x1": ("X1", "엑스트라 겸 시사회 평가단. 배역이 읽히는지 본다"),
 "x2": ("X2", "엑스트라 겸 시사회 평가단. 원리를 본다"),
 "x3": ("X3", "엑스트라 겸 시사회 평가단. 자연스러움(같은 사람으로 보이는지)을 본다"),
}
COLOR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa", "x1": "x", "x2": "x", "x3": "x"}

ABBR = [("헤어 좌표(벡터)", "헤어 하나를 (길이, 묶음, 정돈, 대칭, 실루엣) 숫자 다섯 개로 적은 것. 각 값은 0~1 예시값"),
        ("길이 · 묶음", "길이: 짧다 0 ~ 길다 1. 묶음: 풀었다 0 ~ 묶었다 1, 반묶음은 0.5"),
        ("정돈 · 대칭", "정돈: 흐트러짐 0 ~ 단정함 1. 대칭: 비대칭 0 ~ 대칭 1"),
        ("실루엣", "그림자로 본 머리의 바깥 모양. 둥근 0 ~ 뾰족한 1"),
        ("거리", "두 헤어의 축별 차이를 제곱해 더하고 제곱근을 씌운 값. 다섯 축 최대 √5 ≈ 2.236"),
        ("군중 중심", "엑스트라 헤어의 축별 평균. 주목도의 기준"),
        ("주목도", "군중 중심까지의 거리. 이 편은 0.7 이상이면 눈에 띈다고 본다(예시)"),
        ("흩어짐(표준편차)", "엑스트라들이 한 축에서 평균으로부터 얼마나 퍼져 있는지"),
        ("거리 띠", "0~0.4 헷갈림 · 0.4~0.9 라이벌·동료 · 0.9~1.5 대립 · 1.5 이상 정반대(예시 경계)"),
        ("정반대형 · 거울형", "모든 축을 뒤집은 빌런과, 길이·묶음은 남기고 몇 축만 뒤집은 빌런"),
        ("가중치", "축마다 주는 중요도. 감독의 연출 의도"),
        ("선형 보간", "두 좌표 사이를 비율 t로 섞어 중간을 만드는 방법"),
        ("최근접 이웃", "계산한 좌표와 가장 가까운 견본을 찾아 그 이름을 붙이는 방법"),
        ("k-평균", "중심을 두고 '가까운 쪽에 넣기 → 평균으로 옮기기'를 반복해 무리를 나누는 방법"),
        ("임베딩", "AI가 그림을 바꾼 숫자 묶음. 사람이 뺀 머리색 같은 것도 들어 있다"),
        ("캐릭터 표지 · 고정값", "번 두 개·남색 줄·리본·머리색처럼 어떤 배역에서도 바꾸지 않는 것"),
        ("헤어 시트", "같은 캐릭터의 헤어를 여러 장 나란히 놓은 그림. 원형 확대로 뒷모습을 함께 보인다"),
        ("부분 수정(인페인팅)", "칠한 영역만 다시 그리고 나머지는 그대로 두는 AI 기능")]

KG = [
 ("concept/hair-vector", "Concept", "헤어 좌표(벡터)", "Hair vector", "01_audition.html", "#s1", "헤어 = (길이, 묶음, 정돈, 대칭, 실루엣), 각 0~1"),
 ("method/distance", "Method", "헤어 사이 거리", "Euclidean distance", "01_audition.html", "#s2", "축별 차이의 제곱합에 제곱근. 하루–시아 0.583, 최대 √5"),
 ("concept/back-view", "Concept", "뒷모습으로 매기는 묶음", "Back view and hidden axis", "01_audition.html", "#s3", "정면만 보면 포니테일–히메 컷 거리가 1.015 → 0.173으로 틀린다"),
 ("concept/identity-mark", "Concept", "캐릭터 표지는 고정값", "Identity marks", "01_audition.html", "#s4", "번 두 개·남색 줄·리본·머리색은 축이 아니다"),
 ("concept/crowd-center", "Concept", "군중 중심", "Crowd centroid", "02_hero.html", "#s1", "엑스트라 축별 평균 (0.5, 0.3, 0.6, 0.6, 0.3)"),
 ("method/salience", "Method", "주목도와 이상치", "Salience as outlier distance", "02_hero.html", "#s2", "군중 중심까지 거리. 주인공 0.843, 엑스트라 0.35 이하"),
 ("method/standardize", "Method", "흩어짐으로 나눈 거리", "Standardized distance", "02_hero.html", "#s3", "차이 ÷ 표준편차. 같은 0.2가 길이 0.82, 정돈 4.9"),
 ("concept/silhouette", "Concept", "실루엣과 형태 언어", "Silhouette", "02_hero.html", "#s4", "그림자만으로 구별. 둥근 쪽은 친근, 뾰족한 쪽은 위협"),
 ("method/flip", "Method", "축 뒤집기 — 정반대형", "Opposite villain", "03_villain.html", "#s1", "각 축 1 − 값. 주인공과 거리 1.661"),
 ("concept/mirror", "Concept", "거울형 빌런과 방향", "Mirror villain and cosine", "03_villain.html", "#s2", "길이·묶음 남기고 세 축 뒤집기, 거리 1.311, cos 0.14"),
 ("method/weighted", "Method", "가중치 거리", "Weighted distance", "03_villain.html", "#s3", "실루엣 무게 3 → 거울형 1.562"),
 ("concept/bands", "Concept", "거리 띠와 라이벌", "Distance bands", "03_villain.html", "#s4", "0.4 · 0.9 · 1.5 경계, 라이벌 0.520"),
 ("method/lerp", "Method", "선형 보간 — 흑화", "Linear interpolation", "04_darkening.html", "#s1", "중간 = (1 − t) × 주인공 + t × 빌런"),
 ("method/nearest", "Method", "최근접 이웃", "Nearest neighbor", "04_darkening.html", "#s2", "t = 0.5 머리에 가장 가까운 견본은 하프업(0.229)"),
 ("concept/steps", "Concept", "숫자는 고르게, 눈은 계단으로", "Perceptual steps", "04_darkening.html", "#s3", "한 컷 0.415씩, 견본 이름은 두 번 바뀐다"),
 ("concept/fixed-in-lerp", "Concept", "보간에서 고정값 빼기", "Fixed values in interpolation", "04_darkening.html", "#s4", "표지·머리색·얼굴은 섞지 않는다"),
 ("method/kmeans", "Method", "k-평균 군집", "k-means clustering", "05_ai_director.html", "#s1", "결과는 {주인공·라이벌} 대 {빌런·엑스트라}. 배역은 모른다"),
 ("concept/embedding", "Concept", "AI의 거리(임베딩)", "Embedding distance", "05_ai_director.html", "#s2", "머리색까지 보면 순위가 어긋난다(무게 2에서 1 / 6)"),
 ("method/one-axis-sheet", "Method", "한 축 헤어 시트", "One-axis hair sheet", "05_ai_director.html", "#s3", "아홉 장에서 한 축만, 나머지는 고정 문장"),
 ("method/sheet-prob", "Method", "시트가 모두 맞을 확률", "Probability all sheets match", "05_ai_director.html", "#s4", "p⁹. 0.9⁹ ≈ 0.387"),
 ("method/diagnosis", "Method", "진단 순서", "Diagnosis order", "06_failure_lab.html", "#s1", "① 축 점수 ② 고정값 ③ 거리 설계 ④ 무게·실루엣 ⑤ 시트·보간"),
 ("application/failures", "Application", "헤어 캐스팅 실패 8종", "Eight hair-casting failures", "06_failure_lab.html", "#fails", "정면 점수·뒤집힌 축·표지·표정·튀는 엑스트라·너무 먼 빌런·같은 실루엣·흔들린 시트"),
 ("open/age-drift", "OpenQuestion", "헤어 이름으로 어려 보이는 쏠림", "Apparent age drift from hairstyle names", "06_failure_lab.html", "#drift", "헤어 이름이 나이를 끌어내린다. 성인 나이와 비율을 함께 적는다"),
 ("application/practice", "Application", "실전 연습장", "Practice set", "practice/index.html", "#casting", "캐스팅 보드·흑화 편집실·헤어 문장 공방·진단 데스크"),
 ("analogy/address", "Analogy", "미용실 주문서", "Salon order sheet", "01_audition.html", "#s1", "항목이 정해져 있어야 비교할 수 있다"),
 ("analogy/sneakers", "Analogy", "정장 사이의 운동화", "Sneakers among suits", "02_hero.html", "#s3", "모두 비슷한 축에서는 작은 차이도 튄다"),
 ("analogy/paint", "Analogy", "물감 섞기", "Mixing paint", "04_darkening.html", "#s1", "비율만 정하면 언제 섞어도 같은 색"),
 ("analogy/group-photo", "Analogy", "단체 사진", "Group photo", "05_ai_director.html", "#s4", "모두 눈 뜬 단체 사진은 어렵다 — 한 장씩"),
]
KG_EDGES = [("concept/hair-vector", "motivates", "method/distance"), ("method/distance", "motivates", "concept/back-view"), ("concept/back-view", "motivates", "concept/identity-mark"),
 ("concept/identity-mark", "motivates", "concept/crowd-center"), ("concept/crowd-center", "motivates", "method/salience"), ("method/salience", "motivates", "method/standardize"), ("method/standardize", "motivates", "concept/silhouette"),
 ("concept/silhouette", "motivates", "method/flip"), ("method/flip", "motivates", "concept/mirror"), ("concept/mirror", "motivates", "method/weighted"), ("method/weighted", "motivates", "concept/bands"),
 ("concept/bands", "motivates", "method/lerp"), ("method/lerp", "motivates", "method/nearest"), ("method/nearest", "motivates", "concept/steps"), ("concept/steps", "motivates", "concept/fixed-in-lerp"),
 ("concept/fixed-in-lerp", "motivates", "method/kmeans"), ("method/kmeans", "motivates", "concept/embedding"), ("concept/embedding", "motivates", "method/one-axis-sheet"), ("method/one-axis-sheet", "motivates", "method/sheet-prob"),
 ("method/sheet-prob", "motivates", "method/diagnosis"), ("method/diagnosis", "usedIn", "application/failures"), ("concept/identity-mark", "explains", "open/age-drift"),
 ("method/distance", "explains", "method/salience"), ("method/distance", "explains", "method/weighted"), ("method/distance", "explains", "method/nearest"), ("method/distance", "explains", "method/kmeans"),
 ("concept/crowd-center", "explains", "method/kmeans"), ("concept/identity-mark", "explains", "concept/fixed-in-lerp"), ("concept/silhouette", "explains", "method/weighted"),
 ("analogy/address", "explains", "concept/hair-vector"), ("analogy/sneakers", "explains", "method/standardize"), ("analogy/paint", "explains", "method/lerp"), ("analogy/group-photo", "explains", "method/sheet-prob"),
 ("method/one-axis-sheet", "usedIn", "application/practice"), ("concept/bands", "usedIn", "application/practice")]
REFS = [
 dict(id="hair_sheets_2026", title="헤어 베리에이션 시트·표정 시트 참고 그림 모음(사용자 수집, 18장)과 '앞머리 블록부터 그리는 10단계' 튜토리얼", author="웹 공개 그림(작가 미상 포함)", year=2026, note="얼굴·옷을 고정하고 머리만 바꾸는 시트 형식, 뒷모습 원형 확대, 머리 덩어리 → 가닥 순서의 원리만 참고. 그림·캐릭터는 옮기지 않음."),
 dict(id="macqueen_1967_kmeans", title="Some methods for classification and analysis of multivariate observations", author="James MacQueen", year=1967, note="Proc. 5th Berkeley Symposium, 281-297 — k-평균 군집"),
 dict(id="lloyd_1982", title="Least squares quantization in PCM", author="Stuart P. Lloyd", year=1982, note="IEEE Trans. Information Theory 28(2), 129-137 — '나누기 → 평균으로 옮기기' 반복"),
 dict(id="cover_hart_1967_knn", title="Nearest neighbor pattern classification", author="Thomas Cover, Peter Hart", year=1967, note="IEEE Trans. Information Theory 13(1), 21-27 — 최근접 이웃"),
 dict(id="mahalanobis_1936", title="On the generalised distance in statistics", author="P. C. Mahalanobis", year=1936, note="Proc. National Institute of Sciences of India 2, 49-55 — 흩어짐을 고려한 거리"),
 dict(id="radford_2021_clip", title="Learning Transferable Visual Models From Natural Language Supervision", author="Alec Radford et al.", year=2021, note="ICML 2021. arXiv:2103.00020 — 그림과 글을 같은 숫자 공간(임베딩)에 놓는 모델"),
 dict(id="white_2016_slerp", title="Sampling Generative Networks", author="Tom White", year=2016, note="arXiv:1609.04468 — 생성 모델의 잠재 공간에서 두 점 사이 보간"),
 dict(id="rombach_2022_ldm", title="High-Resolution Image Synthesis with Latent Diffusion Models", author="Robin Rombach et al.", year=2022, note="CVPR 2022. arXiv:2112.10752 — 글 지시로 그림을 만드는 확산 모델(부분 수정 포함)"),
 dict(id="ruiz_2023_dreambooth", title="DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation", author="Nataniel Ruiz et al.", year=2023, note="CVPR 2023. arXiv:2208.12242 — 여러 그림에서 같은 캐릭터를 지키는 문제"),
 dict(id="bancroft_2006", title="Creating Characters with Personality", author="Tom Bancroft", year=2006, note="Watson-Guptill — 캐릭터 디자인의 형태 언어(둥근·네모·세모)와 실루엣"),
 dict(id="prev_08", title="구조 먼저 그리기 연구실 08 · 감정 세기 편", author="안상선", year=2026, note="앞 편. 감정 × 세기와 표정 시트. https://adminmrobo.github.io/drawing_lab_08/"),
 dict(id="prev_07", title="구조 먼저 그리기 연구실 07 · 비지도학습 편", author="안상선", year=2026, note="참고 그림 묶기와 군집. https://adminmrobo.github.io/drawing_lab_07/"),
 dict(id="prev_series", title="구조 먼저 보는 캐릭터 그리기 연구실", author="안상선", year=2026, note="첫 시리즈. 구조·빛·주름 기초와 확산 모델 기초. https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/"),
]
FOOT_LINKS = [("index.html", "목차")] + [(P["file"], f"{P['no']}부") for P in PARTS] + [("practice/index.html", "7부 실전 연습장")]
def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>헤어 다섯 축(길이·묶음·정돈·대칭·실루엣)의 0~1 점수, 견본 헤어 11종과 배역(하루·시아·모아·엑스트라)의 좌표, 눈에 띔 경계(0.7), 거리 띠(0.4 · 0.9 · 1.5), 실루엣 무게(3), 묶음 문턱(0.5), 예시 AI의 머리색 밝기와 무게, 한 장이 맞을 확률(0.8~0.99), 평가단 점수는 모두 원리를 보이기 위한 예시값입니다. 실제 헤어·작품·도구마다 다릅니다. 실험 그림의 머리는 페이지 안에서 좌표로 직접 그린 단순한 도식입니다.</p>
<p>등장인물은 모두 성인 연구원입니다(하루·시아·모아는 20대, 박사는 30대 성인 남성). 그림 속 배역(엑스트라 포함)도 모두 성인이며, 다른 작품의 캐릭터를 닮은 그림은 만들지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
    return f'<img src="{pre}assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{(" class=%s" % cls) if cls else ""}>'

def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))

def art(key, alt, ar="16/9", cap=None, pre="", cls=""):
    if key in ALT:
        if cap == alt:
            cap = ALT[key]
        alt = ALT[key]
    cap_html = f"<figcaption>{E(cap)}</figcaption>" if cap else ""
    if has_img(key):
        return f'<figure class="art {cls}" data-img="{key}"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" loading="lazy" decoding="async">{cap_html}</figure>'
    return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar}" role="img" aria-label="{E(alt)}">'
            f'<b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div>{cap_html}</figure>')

def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css">
</head>
<body data-root="{pre}">
<div id="prog"></div>
"""

def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 헤어 캐스팅 편</i></a><div class="links">{a}</div></div></nav>\n'

def cover(key, cap, cast, pre=""):
    cap = ALT.get(key, cap)
    if has_img(key):
        return f'<div class="cover"><div class="frame" data-img="{key}"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="900" fetchpriority="high" decoding="async"></div></div>\n'
    # 그림이 오기 전 픽셀 대체 표지: 네모 격자 + 픽셀 얼굴 표정 카드 + 픽셀 캐릭터
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    px = []
    MOUTH = [(-1, 1), (0, 0), (1, -1), (1, 1), (-1, -1), (0, 1)]
    for i in range(6):
        fx, fy = 880 + (i % 3) * 210, 140 + (i // 3) * 270
        px.append(f'<rect x="{fx}" y="{fy}" width="180" height="200" fill="#ffffff" stroke="#1e2f6e" stroke-width="8"/>')
        px.append(f'<rect x="{fx+40}" y="{fy+70}" width="20" height="20" fill="#1e2f6e"/><rect x="{fx+120}" y="{fy+70}" width="20" height="20" fill="#1e2f6e"/>')
        b, m = MOUTH[i]
        px.append(f'<rect x="{fx+30}" y="{fy+40 - b*8}" width="40" height="10" fill="#3d4250"/><rect x="{fx+110}" y="{fy+40 - b*8}" width="40" height="10" fill="#3d4250"/>')
        px.append(f'<rect x="{fx+60}" y="{fy+140}" width="60" height="10" fill="#8a3442"/><rect x="{fx+50}" y="{fy+140 - m*10}" width="10" height="10" fill="#8a3442"/><rect x="{fx+120}" y="{fy+140 - m*10}" width="10" height="10" fill="#8a3442"/>')
        if i in (0, 3):
            px.append(f'<rect x="{fx+20}" y="{fy+105}" width="30" height="12" fill="#f28c9b"/><rect x="{fx+130}" y="{fy+105}" width="30" height="12" fill="#f28c9b"/>')
    imgs = "".join(face(k, e, pre) for k, e in cast)
    return f"""<div class="cover"><div class="frame" data-img="{key}"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(px)}</svg>
<span class="cap">{E(cap)}</span><span class="badge">표지 그림 준비 중 · {key}</span><div class="cast" style="image-rendering:pixelated">{imgs}</div></div></div>
"""

def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""

def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru") else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, i, p):
    return (f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" data-panel="{p["key"]}"></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

def step(P, i, s):
    no = P["no"]
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    calm = talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>{calm}' if s.get("math") else f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    img = art(s["img"][0], s["img"][1], s["img"][2], s["img"][1], cls="tall" if s["img"][2] == "2/3" else "") if s.get("img") else ""
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}부 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>그림·애니메이션 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{img}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(q[0], q[1], q[2], q[3], q[4])}
</div></section>
"""

def judge(J):
    rows = ""
    for idx, item in enumerate(J["items"]):
        a, b = J["a"][1][idx], J["b"][1][idx]
        rows += f'<span>{E(item)}</span><span class="bar" title="{J["a"][0]} {a}"><i style="width:{a*10:.0f}%"></i></span><span class="bar" title="{J["b"][0]} {b}"><i style="width:{b*10:.0f}%;background:var(--teal)"></i></span>'
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    tbl = "".join(f"<tr><td>{E(it)}</td><td>{J['a'][1][k]}</td><td>{J['b'][1][k]}</td></tr>" for k, it in enumerate(J["items"]))
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">평가단 채점</div><h2>{E(J['title'])}</h2>
{talk(J['setup'])}
<div class="judge"><h4>평가단 X1·X2·X3 채점</h4>
<div class="score"><span></span><b>{E(J['a'][0])}</b><b>{E(J['b'][0])}</b>{rows}</div>
<div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(J['a'][0])}</th><th>{E(J['b'][0])}</th></tr></thead><tbody>{tbl}<tr><th>합계</th><th>{sa}</th><th>{sb}</th></tr></tbody></table></div>
{talk(J['comments'])}</div>
{talk(J['result'])}
<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p>
</div></section>
"""

def summary(P):
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    return f"""<section id="sum"><div class="wrap"><h2>{P['no']}부 정리</h2>
<div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
"""

def outro(P):
    return f"""<section id="outro"><div class="wrap"><h2>다음으로</h2>{talk(P['outro'])}
<div class="next"><a href="{P['prev'][0]}">{E(P['prev'][1])}</a><a href="{P['next'][0]}">{E(P['next'][1])}</a></div></div></section>
"""


# ---------------- 지식 색인
def kg_block(page, pages):
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page=p, anchor=a, definition=dict(ko=d), source="lab:work/structure_first_drawing_09")
             for i, t, ko, en, p, a, d in KG if p in pages]
    ids = {n["id"] for n in nodes}
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES if "lab:" + s in ids and "lab:" + o in ids]
    raw = dict(version="1.3", page=page, series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title=page, series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""


def failcard(f):
    return f"""<div class="failcard" id="{f['key'].split('_')[0]}"><h3>{E(f['title'])}</h3>
<p><span class="chip">요청</span>{E(f['asked'])}</p>
{art(f["key"], f["alt"], f["ar"].replace(":", "/"), "실패 그림 — 의도적으로 실패하게 요청한 그림")}
<p><span class="chip">증상</span>{E(f['symptom'])}</p>
{quiz(f['q'], f['opts'], f['ans'], f['ok'], f['no'])}
<p><span class="chip">연결된 원리</span><a href="{f['link'][0]}">{E(f['link'][1])}</a></p>
<div class="promptbox"><b>고치는 프롬프트 조각</b><pre>{E(f['fix'])}</pre><button type="button" class="btn copy">복사하기</button></div></div>"""

REFS_DL = ["haru_anime_base.png", "sia_anime_base.png", "moa_anime_base.png", "haru_sheet.png", "sia_sheet.png", "moa_sheet.png", "doctor_sheet.png", "fruitfly_sprites_6.png", "jupanbot_ref_genspark_v0.png", "pixel_style_ref_prev_cover.png"]
def resbox(t):
    return f'<p style="background:#fff7ec;border-left:4px solid var(--orange);padding:8px 12px;border-radius:6px">{E(t)}</p>' if t else ""

def make_section(P, pre=""):
    tasks = MAKE.get(P["no"])
    if not tasks:
        return ""
    refs = " · ".join(f'<a href="{pre}assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in REFS_DL)
    out = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">{P['no']}부 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p>이 부에서 배운 원리를 그림 생성 AI(Genspark 등)로 직접 확인합니다. 실습은 두 가지입니다. <b>A</b>는 이 페이지 그림을 만드는 프롬프트(그림이 들어오면 그 그림을 만든 문장 그대로), <b>B</b>는 원리를 하나 빼거나 바꾼 비교용 문장입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화를 열고 아래 '첨부'에 적힌 참고 그림을 올립니다.</li><li>A를 붙여 넣어 만들고, 확인표로 결과를 점검합니다.</li><li>B는 A를 만든 대화에 이어서 넣습니다. B 문장 끝의 'Same image. Change only: …' 줄이 바뀌는 한 가지입니다. 차이가 약하면 <b>새 대화</b>에서 같은 참고 그림을 첨부하고 B 문장 전체를 넣어 처음부터 만듭니다. 구도가 흔들리면 'keep the same framing'을 덧붙입니다.</li><li>결과는 매번 다릅니다. 확인표가 맞으면 성공입니다.</li></ol>
<p class="hint" style="margin-top:8px">참고 그림 내려받기: {refs}</p></div>"""
    for i, t in enumerate(tasks, 1):
        A = PROMPTS[t["key"]][4]
        att = ATTACH_OF[CONV_OF[t["key"]]]
        ar = "16/9" if "16:9" in A.split("\n")[0] else "2/3"
        B = PROMPTS[t["b_key"]][4]
        chk = "".join(f'<li>{E(c)}' + (f' <a href="{l}">원리 보기</a>' if l else "") + "</li>" for c, l in t["check"])
        tip = f'<p class="hint">{E(t["tip"])}</p>' if t.get("tip") else ""
        out += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(t['title'])}</h3><p>{E(t['goal'])}</p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 만드는 프롬프트</b><p class="hint">첨부: {E(att)}</p><pre>{E(A)}</pre><button type="button" class="btn copy">복사하기</button></div>
<div>{art(t['key'], PROMPTS[t['key']][3], ar, "A 결과 — Genspark로 만든 그림", pre)}</div></div>
<div class="pair"><div class="promptbox"><b>{E(t['b_title'])}</b><p class="hint">첨부: {E(att)}</p><pre>{E(B)}</pre><button type="button" class="btn copy">복사하기</button></div><div>{art(t['b_key'], PROMPTS[t['b_key']][3], ar, "B 결과", pre)}</div></div>
<h4>결과에서 확인할 것</h4><ol>{chk}</ol>{tip}{resbox(RESULT.get(t['key'], t['res']))}</div>"""
    return out + "</div></section>"

FLOW = [
 (1, "오디션", "'긴 머리' 같은 말로는 두 헤어를 비교할 수 없다", "다섯 축·거리·뒷모습·표지"),
 (2, "주인공 캐스팅", "숫자로 적어도 '얼마나 달라야 눈에 띄는지' 기준이 없다", "군중 중심·주목도·흩어짐·실루엣"),
 (3, "빌런 캐스팅", "멀게만 하면 빌런이 다른 작품 사람처럼 따로 논다", "정반대형·거울형·가중치·거리 띠"),
 (4, "흑화 장면", "처음과 끝만 정하면 중간 장면이 들쭉날쭉하다", "선형 보간·최근접 이웃·계단·고정값"),
 (5, "AI 캐스팅 디렉터", "AI는 비슷한 것끼리 묶을 뿐 배역을 모른다", "k-평균·임베딩·한 축 시트·곱셈 확률"),
 (6, "실패 사례 실험실", "원리를 알아도 촬영장에서는 실패한다", "진단 순서·실패 8종·어려 보이는 쏠림"),
 (7, "실전 연습장", "배운 것을 한 화면에서 함께 다뤄 본다", "캐스팅 보드·흑화 편집실·헤어 문장 공방·진단 데스크"),
]
def flow_strip(cur=None, pre=""):
    files = {P["no"]: P["file"] for P in PARTS}
    files[7] = "practice/index.html"
    cells = []
    for n, t, _, _ in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="{pre}{files[n]}"{mark}><b>{n}부</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(120px,1fr));margin-top:16px">' + "".join(cells) + "</div>"

def build_part(P):
    t = f"{SERIES} {P['no']}부 — {P['title']}"
    s = head(t, P["desc"], P["og"], P["file"])
    navl = [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(P["steps"])]
    if P.get("fails"): navl += [("#fails", "실패 8종")]
    navl += [("#make", "직접 만들기"), ("#judge", "평가"), ("#sum", "정리"), (P["next"][0], "다음 →")]
    s += nav(navl)
    s += cover(P["cover_key"], P["cover_cap"], P["cover_cast"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['kicker'])}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(P['intro'])}{flow_strip(P['no'])}</div></section>
"""
    for k, st in enumerate(P["steps"]):
        s += step(P, k + 1, st)
    if P.get("fails"):
        s += f'<section class="room" id="fails"><div class="wrap"><div class="roomno">{P["no"]}부 · 실패 여덟 가지</div><h2>헤어 캐스팅 실패 8종 진단</h2><p class="muted">요청과 실패한 그림을 보고, 처음 걸리는 점검 항목을 고른 뒤 연결된 원리와 고치는 문장 조각을 확인합니다. 실패 그림은 일부러 실패하도록 요청한 그림입니다. 도구가 실수를 고쳐 그려 실패가 재현되지 않으면, 그림은 그대로 두고 "결과는 매번 다르니 직접 확인하라"는 사례로 봅니다. 잘못된 모습은 연결된 원리 단계의 실험에서 볼 수 있습니다.</p>'
        s += "".join(failcard(f) for f in P["fails"])
        d = P["drift"]
        s += f'<div class="failcard" id="drift"><h3>{E(d["title"])}</h3>' + "".join(f"<p>{E(x)}</p>" for x in d["body"]) + '<p><span class="chip">연결된 원리</span><a href="01_audition.html#s4">1부 4단계 캐릭터 표지는 고정값</a> · <a href="#s1">6부 진단 ② 고정값</a></p></div></div></section>'
    s += make_section(P)
    s += judge(P["judge"]) + summary(P) + outro(P)
    s += kg_block(P["file"].replace(".html", ""), [P["file"]])
    s += footer()
    open(os.path.join(ROOT, P["file"]), "w").write(s)

def build_index():
    t = f"{SERIES} — 헤어를 좌표로, 배역을 거리로"
    d = "헤어스타일을 길이·묶음·정돈·대칭·실루엣 다섯 축의 좌표로 적고, 연구실 촬영장에서 주인공·빌런·라이벌·엑스트라의 헤어를 거리로 설계합니다. 평균·표준편차·가중치 거리·선형 보간·최근접 이웃·k-평균·임베딩을 배역 캐스팅으로 익힙니다."
    s = head(t, d, "og_index.jpg", "index.html")
    s += nav([("#howto", "읽는 법"), ("#hairmap", "헤어 지도"), ("#parts", "편 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", "연구실 촬영장 · 카메라 앞의 배우 하루·시아·모아와 감독 박사, 촬영기사 주판봇, 분장 감독 초파리", [("fruitfly", "e09"), ("haru", "e19"), ("doctor", "e14"), ("sia", "e10"), ("moa", "e14"), ("jupanbot", "e16")])
    cards = [("haru", "e19", "1부 · 배우 셋", "오디션", "헤어를 숫자 다섯 개로, 두 헤어의 거리, 뒷모습으로 매기는 묶음, 바꾸면 안 되는 표지."),
             ("x2", "e13", "2부 · 하루와 엑스트라", "주인공 캐스팅", "군중 중심(평균), 주목도(이상치), 흩어짐으로 나눈 거리, 실루엣."),
             ("moa", "e24", "3부 · 모아·시아", "빌런 캐스팅", "정반대형과 거울형, 방향(cos), 가중치 거리, 라이벌의 거리 띠."),
             ("haru", "e24", "4부 · 하루", "흑화 장면", "선형 보간, 최근접 이웃, 계단처럼 보이는 변화, 섞지 않는 고정값."),
             ("sia", "e10", "5부 · 전원", "AI 캐스팅 디렉터", "k-평균 군집, AI의 거리(임베딩), 한 축 헤어 시트, 곱셈 확률."),
             ("jupanbot", "e20", "6부 · 의도적 실패 8종", "실패 사례 실험실", "진단 순서와 실패 여덟 가지, 헤어 이름으로 어려 보이는 쏠림."),
             ("x1", "e16", "7부 · 마지막 장", "실전 연습장", "캐스팅 보드·흑화 편집실·헤어 문장 공방·진단 데스크.")]
    files = [P["file"] for P in PARTS] + ["practice/index.html"]
    cardh = "".join(f'<a class="card" href="{files[i]}">{face(k, e)}<span class="n">{E(n)}</span><h3>{E(h)}</h3><p>{E(p)}</p></a>' for i, (k, e, n, h, p) in enumerate(cards))
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특별편 · 그리기와 렌더링 · 아홉 번째 편</span>
<h1>구조 먼저 그리기 연구실 09<br>헤어 캐스팅 편 — 헤어를 좌표로, 배역을 거리로</h1>
<p class="lead">연구실이 드라마를 찍습니다. 감독은 박사, 촬영기사는 주판봇, 분장 감독은 초파리, 배우는 하루·시아·모아, 엑스트라는 X1·X2·X3입니다. 헤어 하나를 <b>숫자 다섯 개(길이·묶음·정돈·대칭·실루엣)</b>로 적으면, 두 헤어가 얼마나 다른지 <b>거리</b>로 잴 수 있습니다. 그 거리로 군중 속 주인공을 띄우고, 빌런이 어느 축을 뒤집을지 고르고, 주인공이 서서히 흑화하는 장면을 이어 붙이고, AI가 보는 거리와 사람이 정한 거리를 비교합니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("헤어스타일을 다섯 축의 좌표로 적고, 주인공·빌런·라이벌·엑스트라의 헤어를 거리로 설계하고, 흑화 장면을 보간으로 잇고, AI의 거리와 사람의 거리를 비교합니다.", "'화려하게', '반대로' 같은 말로 헤어를 정하면 주인공이 군중에 묻히거나 빌런이 다른 작품 사람처럼 따로 놉니다. 숫자로 적어야 '얼마나'를 정할 수 있습니다.", "캐릭터 설정 시트의 헤어 기록, 주인공·빌런·조연의 헤어 설계, 헤어 베리에이션 시트, AI에게 '한 축만 바꿔' 요청하는 문장에 씁니다.", ABBR)}</div></section>
<section id="howto"><div class="wrap"><h2>읽는 순서와 시간</h2><div class="box"><ul style="margin:0;padding-left:20px">
<li><b>처음부터 차례로</b>(권장): 부마다 실험을 눌러 보며 25~35분, 전체 4시간 안팎입니다.</li>
<li><b>앞 편을 안 봤다면</b>: 바로 읽어도 됩니다. 낱말은 다시 설명합니다. 표정 시트와 감정 세기는 <a href="{INT_SITE}">08 감정 세기 편</a>, 참고 그림 묶기는 <a href="{UNSUP_SITE}">07 비지도학습 편</a>, 빛·확산 모델 기초는 <a href="{FIRST_SITE}">구조 먼저 보는 캐릭터 그리기 연구실</a>에 있습니다.</li>
<li><b>그림 설계가 급하다면</b>: 1부 → 2부 2단계 → 3부 → 6부. <b>AI 헤어 시트가 급하다면</b>: 1부 4단계 → 5부 3·4단계 → 7부 헤어 문장 공방.</li>
<li>부마다 <b>프롬프트로 직접 만들어 보기 2개</b>가 있습니다. A·B 그림은 Genspark로 실제로 만든 결과이고, 무엇이 달라졌는지(또는 달라지지 않았는지) 그대로 적었습니다.</li>
<li>각 부 끝의 <b>평가단 채점</b>은 이야기 속 예시 점수입니다. 확인 퀴즈와 실전 연습장 미션으로 스스로 점검하세요.</li></ul></div></div></section>
<section id="hairmap"><div class="wrap"><h2>헤어 지도 — 견본 11종과 배역</h2>
<p class="muted">다섯 축 가운데 두 축을 골라 헤어를 점으로 찍었습니다. 축을 바꾸면 가까워 보이던 헤어가 멀어지기도 합니다. 헤어를 고르면 그 좌표의 머리 모양을 그려 줍니다.</p>
<p class="hint">헤어를 다섯 축으로 볼지, 점수를 어떻게 매길지는 이 편의 약속입니다. 실제로는 컬·앞머리·숱 같은 축이 더 있습니다.</p>
<div class="panel"><div class="ph"><b>헤어 지도</b><small>견본 11종(회색)과 배역(색) · 축을 바꾸고 헤어를 골라 보세요</small></div><div data-panel="p0_map"></div><div class="ctrl"></div><div class="readout" aria-live="polite"></div></div></div></section>
<section id="parts"><div class="wrap"><h2>편 목록</h2>
<p class="muted">배우는 하루(주인공)·시아(라이벌)·모아(빌런), 엑스트라 겸 시사회 평가단은 X1·X2·X3, 감독은 박사, 촬영기사는 주판봇, 분장 감독은 초파리입니다. 부마다 주판봇과 초파리가 각자의 안을 내고 평가단이 점수를 매깁니다.</p>
<div class="cards">{cardh}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1부부터 7부까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>부</th><th>제목</th><th>이 부를 배우는 까닭</th><th>핵심</th></tr></thead><tbody>
{''.join(f"<tr><td>{n}</td><td>{E(t)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t, a, b in FLOW)}</tbody></table></div>
<h3 style="margin-top:22px">한눈에 보는 배역과 숫자 (예시값)</h3>
<div class="tbl"><table><thead><tr><th>배역</th><th>헤어 좌표 (길이, 묶음, 정돈, 대칭, 실루엣)</th><th>숫자</th><th>배우는 곳</th></tr></thead><tbody>
<tr><td>군중 중심(엑스트라 평균)</td><td>(0.5, 0.3, 0.6, 0.6, 0.3)</td><td>엑스트라는 중심에서 0.35 이하</td><td><a href="02_hero.html#s1">2부 1단계</a></td></tr>
<tr><td>주인공 · 하루</td><td>(0.4, 1, 0.8, 1.0, 0.2) 양쪽 번</td><td>주목도 0.843</td><td><a href="02_hero.html#s2">2부 2단계</a></td></tr>
<tr><td>정반대형 빌런 · 모아</td><td>(0.6, 0, 0.2, 0, 0.8)</td><td>주인공과 1.661</td><td><a href="03_villain.html#s1">3부 1단계</a></td></tr>
<tr><td>거울형 빌런 · 모아</td><td>(0.4, 1, 0.2, 0, 0.8)</td><td>1.311, 실루엣 무게 3이면 1.562</td><td><a href="03_villain.html#s2">3부 2·3단계</a></td></tr>
<tr><td>라이벌 · 시아</td><td>(0.9, 1, 0.9, 1.0, 0.1) 하이 포니테일</td><td>주인공과 0.520</td><td><a href="03_villain.html#s4">3부 4단계</a></td></tr>
<tr><td>흑화 한가운데(t = 0.5)</td><td>(0.5, 0.5, 0.5, 0.5, 0.5)</td><td>가장 가까운 견본 하프업 0.229</td><td><a href="04_darkening.html#s2">4부 2단계</a></td></tr>
</tbody></table></div>
<p class="hint">헤어 시트·표정 시트의 '하나만 바꾸기' 원리는 <a href="{INT_SITE}">08 감정 세기 편</a>의 표정 시트 18장과 이어집니다.</p></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01" if k in ("haru","sia","moa") else "e13")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in ["doctor","haru","sia","moa","jupanbot","fruitfly","x1","x2","x3"])}</div>
<p class="hint" style="margin-top:10px">하루·시아·모아와 엑스트라 X1·X2·X3은 20대 성인, 박사는 30대 성인 남성입니다. 배역에 맞춘 헤어는 분장(가발·스타일링)이라는 설정이며, 캐릭터 표지와 머리색은 바꾸지 않습니다. 의상은 어깨·쇄골까지 드러나는 정도까지만 씁니다.</p></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>사용자가 모은 헤어 베리에이션 시트·표정 시트 참고 그림과 '앞머리 블록부터 그리는 헤어 10단계' 튜토리얼에서 원리만 가져왔습니다. 얼굴·옷을 고정하고 머리 하나만 바꾸는 시트 형식, 정면에서 숨는 정보를 보이는 뒷모습 원형 확대, 덩어리를 먼저 잡고 가닥을 나누는 순서입니다. 참고 그림의 캐릭터·그림·문장은 옮기지 않았고, 유명 작품 캐릭터의 디자인도 쓰지 않았습니다. 모든 그림은 연구실 캐릭터로 새로 만듭니다.</p>
<p>다섯 축과 점수, 군중 중심·눈에 띔 경계·거리 띠·실루엣 무게·묶음 문턱, 예시 AI의 머리색 무게는 이 편이 원리를 보이려고 만든 예시 모형입니다. k-평균은 MacQueen(1967)·Lloyd(1982), 최근접 이웃은 Cover·Hart(1967), 흩어짐을 고려한 거리는 Mahalanobis(1936), 그림 임베딩은 Radford 외(2021), 잠재 공간 보간은 White(2016), 형태 언어와 실루엣은 Bancroft(2006)를 참고해 쉽게 풀었습니다. AI 부분 수정과 캐릭터 일관성은 Rombach 외(2022), Ruiz 외(2023)를 참고했습니다.</p>
<p>실험의 머리 그림은 모두 페이지 안에서 좌표로 직접 계산해 그립니다. 그림 60장(표지 8장은 16비트 RPG 픽셀풍, 본문 20·직접 만들기 24·실패 8장은 애니풍)은 Genspark(gpt-image-2)로 만들었고, 요청문은 저장소 docs/의 zip에 있습니다. 요청과 다르게 나온 그림은 설명을 실제 그림에 맞춰 적었고, 직접 만들기의 '실제 결과'에 A·B 차이를 그대로 기록했습니다. 실험은 그림 없이도 모두 동작합니다.</p></div></section>
"""
    s += kg_block("index", [P["file"] for P in PARTS] + ["practice/index.html"])
    s += footer()
    open(os.path.join(ROOT, "index.html"), "w").write(s)

R6 = lambda name, lab, mn, mx, st, v: f'<label>{lab} <input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
AXL = [("길이", "짧다", "길다"), ("묶음", "풀었다", "묶었다"), ("정돈", "흐트러짐", "단정함"), ("대칭", "비대칭", "대칭"), ("실루엣", "둥근", "뾰족한")]
def build_practice():
    pre = "../"
    t = f"{SERIES} 7부 — 실전 연습장"
    d = "캐스팅 보드(배역에 맞는 헤어 좌표 만들기), 흑화 편집실(중간 머리의 견본 이름 맞히기), 헤어 문장 공방(AI 헤어 시트 문장 조립), 진단 데스크(실패 원인 맞히기) 네 곳을 직접 운영하며 1~6부를 함께 연습합니다."
    s = head(t, d, "og_07.jpg", "practice/index.html", pre)
    s += nav([("#casting", "캐스팅 보드"), ("#darkroom", "흑화 편집실"), ("#workshop", "공방"), ("#desk", "진단 데스크"), ("#wrap", "마무리")], pre)
    s += cover("cover_07", "연구실 촬영장 연습대 · 실전 연습장", [("haru", "e19"), ("doctor", "e16"), ("fruitfly", "e09"), ("jupanbot", "e16")], pre)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">7부 · 마지막 장</span><h1>실전 연습장</h1>
<p class="lead">네 곳의 작업대를 직접 운영합니다. <span style="color:var(--green)">초록 조작판</span>은 주어진 환경(배역·장면·요청), <span style="color:var(--blue)">파랑 조작판</span>은 내 결정입니다. 미션은 직접 조작해야 판정됩니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="practice"><div class="wrap">
<div class="tabs" role="tablist"><button type="button" data-t="casting">캐스팅 보드</button><button type="button" data-t="darkroom">흑화 편집실</button><button type="button" data-t="workshop">헤어 문장 공방</button><button type="button" data-t="desk">진단 데스크</button></div>
"""
    def sc(id_, title, situ, env, me, missions, back, extra_g1=""):
        ms = "".join(f"<li>{E(m)}</li>" for m in missions)
        bk = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in back)
        return f"""<div class="scene" id="{id_}"><h2>{E(title)}</h2><div class="box"><b>상황</b> — {E(situ)}</div>
<div class="panel"><div class="ph"><b>조작판</b><small>초록 = 주어진 환경 · 파랑 = 내 결정</small></div>
<div class="ctrl ctl-env">{env}</div><div class="ctrl ctl-me">{me}</div>
<div class="board" aria-live="polite"></div>
<div class="pair"><div class="g1">{extra_g1}</div><div class="g2"></div></div>
<div class="talk"></div>
<h4>미션</h4><ol class="missions">{ms}</ol></div>
<p class="muted">배운 곳 다시 보기: {bk}</p></div>
"""
    sl = "".join(R6(f"a{i}", f"{n} ({a} 0 ~ {b} 1)", 0, 1, 0.05, v) for i, ((n, a, b), v) in enumerate(zip(AXL, [0.5, 0.3, 0.6, 0.6, 0.3])))
    s += sc("casting", "캐스팅 보드 — 배역에 맞는 헤어 좌표 만들기", "배역이 주어집니다. 다섯 축을 움직여 판정표가 모두 '맞음'이 되게 하세요. 처음 머리는 군중 중심(엑스트라 평균)입니다. 오른쪽은 기준이 되는 주인공과 엑스트라입니다.",
            '<label>배역 <select name="role"><option value="hero" selected>주인공 · 하루</option><option value="vopp">정반대형 빌런 · 모아</option><option value="vmir">거울형 빌런 · 모아</option><option value="rival">라이벌 · 시아</option></select></label>',
            sl, ["주인공 맞추기 — 군중 중심에서 0.7 이상, 둥근 실루엣", "거울형 빌런 맞추기 — 주인공과 같은 축 2개 이상 남기기", "네 배역을 모두 한 번씩 맞추기"],
            [("02_hero.html#s2", "2부 2단계 주목도"), ("03_villain.html#s2", "3부 2단계 거울형"), ("03_villain.html#s4", "3부 4단계 거리 띠")])
    s += sc("darkroom", "흑화 편집실 — 중간 머리의 견본 이름 맞히기", "흑화 비율 t를 고르면 그 컷의 머리 좌표가 나옵니다. 견본 11종 가운데 가장 가까운 헤어를 골라 분장팀에 주문하세요.",
            '<label>흑화 비율 t <select name="t"><option value="0.25" selected>0.25</option><option value="0.5">0.5</option><option value="0.75">0.75</option><option value="1">1</option></select></label>',
            '<div class="hopts" style="width:100%"></div>', ["3번 연속 맞히기", "t 값 세 가지 이상에서 맞히기", "모두 5번 맞히기"],
            [("04_darkening.html#s1", "4부 1단계 선형 보간"), ("04_darkening.html#s2", "4부 2단계 최근접 이웃")])
    s += sc("workshop", "헤어 문장 공방 — AI 헤어 문장 조립", "요청 상황에 맞춰 헤어 문장을 조립합니다. 고정 문장·캐릭터 표지·장수·뒷모습 확대·금지 줄을 상황에 맞게 넣고, 바꿀 축은 하나만 고릅니다.",
            '<label>요청 상황 <select name="job"><option value="sheet">헤어 시트 아홉 장</option><option value="role">빌런 분장 한 장</option><option value="scene">흑화 다섯 컷</option></select></label>',
            '<label>캐릭터 <select name="who"><option value="haru" selected>하루</option><option value="sia">시아</option><option value="moa">모아</option></select></label>'
            '<label>바꿀 축 하나 <select name="ax"><option value="0">길이</option><option value="1" selected>묶음</option><option value="2">정돈</option><option value="3">대칭</option><option value="4">실루엣</option></select></label>'
            '<label>장수 <select name="n"><option value="1">1장</option><option value="5">5장</option><option value="9">9장</option></select></label>'
            '<label><input type="checkbox" name="fix"> 고정 문장(얼굴·옷·표정·빛·구도)</label><label><input type="checkbox" name="mk"> 캐릭터 표지 줄</label><label><input type="checkbox" name="back"> 뒷모습 원형 확대</label><label><input type="checkbox" name="neg"> 금지 줄(글자·교복·어려 보임)</label>',
            ["헤어 시트 아홉 장 문장 완성하기", "묶음 축으로 헤어 시트 문장 완성하기", "세 가지 요청 상황의 문장을 모두 완성하기"],
            [("05_ai_director.html#s3", "5부 3단계 한 축 시트"), ("01_audition.html#s4", "1부 4단계 표지"), ("04_darkening.html#s3", "4부 3단계 다섯 컷")],
            '<div class="promptbox"><b>조립된 헤어 문장</b><pre aria-live="polite"></pre><button type="button" class="btn copy">복사하기</button></div>')
    s += sc("desk", "진단 데스크 — 원인 맞히기", "헤어 캐스팅 실패의 증상이 하나씩 들어옵니다. 원인을 고르세요. 순서: ① 축 점수 → ② 고정값 → ③ 거리 설계 → ④ 무게·실루엣 → ⑤ 시트·보간.",
            '<span class="hint">환경: 증상은 무작위로 들어옵니다.</span>',
            '<div style="width:100%"><p class="sym" style="font-weight:600"></p><div class="opts deskopts"></div></div>',
            ["3개 연속 정답", "8종 원인을 모두 한 번 이상 맞히기", "틀리지 않고 5개 맞히기"],
            [("06_failure_lab.html#s1", "6부 진단 순서"), ("06_failure_lab.html#fails", "6부 실패 8종")])
    s += f"""</div></section>
<section id="wrap"><div class="wrap"><h2>마무리 — 네 작업대를 하나로 묶으면</h2>
<div class="box"><p>캐스팅 보드에서 정한 좌표는 흑화 편집실의 출발점과 도착점이 됩니다. 편집실에서 고른 견본 이름은 공방의 헤어 문장에 들어가고, 진단 데스크에서 틀린 원인은 대부분 앞의 세 곳 가운데 하나에서 빠진 조각입니다.</p>
<p><b>실제 그림으로 이어 가기</b> — ① 내 캐릭터의 평소 헤어를 다섯 축으로 적고 표지를 고정값으로 정합니다. ② 캐스팅 보드에서 배역 헤어를 정해 거리를 확인합니다. ③ 헤어 문장 공방에서 문장을 조립해 그림 생성 AI에 넣습니다(기준 한 장 → 나머지는 그 그림을 첨부해 한 장씩). ④ 나온 그림을 각 부의 '결과에서 확인할 것'과 6부 진단 순서로 점검합니다.</p>
<p class="hint">주의할 점: 이 연습장의 기준값(눈에 띔 0.7, 거리 띠, 같은 축 ±0.1, 견본 11종)은 원리를 보이기 위한 예시입니다. 실제 작품과 도구마다 다릅니다.</p></div>
<div class="next"><a href="{pre}06_failure_lab.html">← 6부 실패 사례 실험실</a><a href="{pre}index.html">목차로 →</a></div></div></section>
"""
    s += kg_block("practice_index", ["practice/index.html"])
    s += footer(pre)
    open(os.path.join(ROOT, "practice", "index.html"), "w").write(s)

if __name__ == "__main__":
    JS = ["js_base.js", "js_practice_util.js", "js_tools.js", "js_hair.js", "js_panels.js", "js_practice.js", "js_tail.js"]
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    build_practice()
    import add_dolls; add_dolls.run()  # 인형으로 직접 돌려 보기
    print("built", len(PARTS) + 2, "pages")
