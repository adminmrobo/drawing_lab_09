# -*- coding: utf-8 -*-
"""본문 '숫자로 한 번 해 보기'·퀴즈·정리 숫자와 평가 점수 검산. python3 build/check_numbers.py
좌표는 js_hair.js(HS·CAST)와 같은 값이다."""
import sys, os, math, re
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3
from content_b import P4, P5, P6, FAILS
from content_make import MAKE
ok = True
def chk(name, got, want, tol=0.0015):
    global ok
    good = abs(got - want) <= tol
    ok &= good
    print(("OK " if good else "XX "), name, round(got, 4), "기대", want)
d = lambda a, b, w=None: math.sqrt(sum((w[i] if w else 1) * (a[i] - b[i]) ** 2 for i in range(5)))
mean = lambda L: tuple(sum(x[i] for x in L) / len(L) for i in range(5))
sd = lambda L: [math.sqrt(sum((x[i] - mean(L)[i]) ** 2 for x in L) / len(L)) for i in range(5)]
lerp = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))
def cosc(a, b, c):
    x = [a[i] - c[i] for i in range(5)]; y = [b[i] - c[i] for i in range(5)]
    return sum(p * q for p, q in zip(x, y)) / math.sqrt(sum(p * p for p in x) * sum(q * q for q in y))
# js_hair.js와 같은 값을 읽어 온다
JS = open(os.path.join(os.path.dirname(__file__), "js_hair.js")).read()
HS = {k: tuple(map(float, v.split(","))) for k, _, v in re.findall(r"\['(\w+)','([^']+)',\[([\d.,]+)\]\]", JS)}
CAST = {k: tuple(map(float, v.split(","))) for k, v in re.findall(r"(\w+):\['[^']+','\w+',\[([\d.,]+)\]\]", JS)}
H, V1, V2, R = CAST["hero"], CAST["vopp"], CAST["vmir"], CAST["rival"]
X = [CAST["x1"], CAST["x2"], CAST["x3"]]; C = mean(X)
nearest = lambda v: min(HS.items(), key=lambda kv: d(v, kv[1]))
# 1부
chk("1-2 하루–시아", d(CAST["haru0"], CAST["sia0"]), 0.583); chk("1-2 두 축", math.hypot(0.1, 0.5), 0.510); chk("1-2 하루–모아", d(CAST["haru0"], CAST["moa0"]), 0.529)
chk("1-2 최대", math.sqrt(5), 2.236); chk("1-2 퀴즈", math.hypot(0.3, 0.4), 0.5)
mis = (HS["pony"][0], 0) + HS["pony"][2:]
chk("1-3 포니–히메", d(HS["pony"], HS["hime"]), 1.015); chk("1-3 잘못 매김", d(mis, HS["hime"]), 0.173)
# 2부
for i, w in enumerate((0.5, 0.3, 0.6, 0.6, 0.3)): chk(f"2-1 중심 {i}", C[i], w)
chk("2-1 주인공 넣은 묶음", (sum(x[1] for x in X) + H[1]) / 4, 0.475); chk("2-1 퀴즈", (0.3 + 0.6 + 0.9) / 3, 0.6)
chk("2-2 주목도", d(H, C), 0.843); chk("2-2 X1", d(X[0], C), 0.335); chk("2-2 X2", d(X[1], C), 0.1); chk("2-2 X3", d(X[2], C), 0.35)
s = sd(X); chk("2-3 길이 흩어짐", s[0], 0.245); chk("2-3 정돈 흩어짐", s[2], 0.041); chk("2-3 묶음 흩어짐", s[1], 0.082)
chk("2-3 길이 z", 0.2 / s[0], 0.82, 0.005); chk("2-3 정돈 z", 0.2 / s[2], 4.9, 0.005); chk("2-3 퀴즈 묶음", 0.1 / 0.05, 2); chk("2-3 퀴즈 길이", 0.1 / 0.25, 0.4)
# 3부
chk("3-1 뒤집기", d(H, tuple(round(1 - x, 2) for x in H)), 1.661); chk("3-1 정반대 좌표 일치", sum(abs(a - round(1 - b, 2)) for a, b in zip(V1, H)), 0)
chk("3-1 비율", d(H, V1) / math.sqrt(5), 0.74, 0.005)
chk("3-2 거울형", d(H, V2), 1.311); chk("3-2 cos 정반대", cosc(H, V1, C), -0.75, 0.005); chk("3-2 cos 거울", cosc(H, V2, C), 0.14, 0.005); chk("3-2 cos 라이벌", cosc(H, R, C), 0.84, 0.01)
W = (1, 1, 1, 1, 3); chk("3-3 거울 무게", d(H, V2, W), 1.562); chk("3-3 정반대 무게", d(H, V1, W), 1.865); chk("3-3 퀴즈", math.sqrt(4 * 0.25), 1)
chk("3-4 라이벌", d(H, R), 0.520); chk("3-4 보브", d(H, HS["bob"]), 1.011); chk("3-4 로우 번", d(H, HS["lowbun"]), 0.3)
# 4부
chk("4-1 t=0.25 묶음", lerp(H, V1, 0.25)[1], 0.75); chk("4-1 t=0.5 모두 0.5", sum(abs(x - 0.5) for x in lerp(H, V1, 0.5)), 0); chk("4-1 t=0.5 거리", 0.5 * d(H, V1), 0.831)
chk("4-1 t=0.25 거리", 0.25 * d(H, V1), 0.415); chk("4-1 t=0.75 거리", 0.75 * d(H, V1), 1.246)
want = [("lowbun", 0.3), ("halfup", 0.361), ("halfup", 0.229), ("wolf", 0.439), ("wolf", 0.346)]
for t, (k, v) in zip((0, 0.25, 0.5, 0.75, 1), want):
    nk, nv = nearest(lerp(H, V1, t)); good = nk == k; ok &= good; chk(f"4-2 t={t} {k}", d(lerp(H, V1, t), HS[k]), v)
    if not good: print("XX 4-2 견본", t, nk)
m2 = sorted(d(lerp(H, V1, 0.5), v) for v in HS.values())[1]; chk("4-2 둘째(메시 번)", m2, 0.608)
chk("4-3 한 구간", d(H, V1) / 4, 0.415); chk("4-3 퀴즈", 1.6 / 4, 0.4)
for n in (4, 8):
    names = [nearest(lerp(H, V1, i / n))[0] for i in range(n + 1)]; ch = sum(1 for i in range(1, n + 1) if names[i] != names[i - 1])
    good = ch == 2; ok &= good; print(("OK " if good else "XX "), f"4-3 {n}구간 이름 바뀜", ch)
# 5부 k-평균
keys = ["hero", "vopp", "rival", "vmir", "x1", "x2", "x3"]; cen = [CAST["x2"], H]
for it in range(4):
    lab = [0 if d(CAST[k], cen[0]) <= d(CAST[k], cen[1]) else 1 for k in keys]
    cen = [mean([CAST[k] for k, l in zip(keys, lab) if l == g]) for g in (0, 1)]
good = [k for k, l in zip(keys, lab) if l == 1] == ["hero", "rival"]; ok &= good; print(("OK " if good else "XX "), "5-1 무리", [k for k, l in zip(keys, lab) if l == 1])
chk("5-1 라이벌–X2", d(R, CAST["x2"]), 0.995); chk("5-1 거울–X2", d(V2, CAST["x2"]), 1.086)
for i, w in enumerate((0.65, 1, 0.85, 1.0, 0.15)): chk(f"5-1 주연 중심 {i}", cen[1][i], w)
for i, w in enumerate((0.5, 0.38, 0.44, 0.36, 0.5)): chk(f"5-1 나머지 중심 {i}", cen[0][i], w)
BR = {"haru": 0.75, "sia": 0.05, "moa": 0.65, "x1": 0.4, "x2": 0.45, "x3": 0.55}; WHO = {"vopp": "moa", "vmir": "moa", "rival": "sia", "x1": "x1", "x2": "x2", "x3": "x3"}
ai = lambda k, cw: math.sqrt(d(H, CAST[k]) ** 2 + (cw * (BR[WHO[k]] - BR["haru"])) ** 2)
chk("5-2 시아 무게1", ai("rival", 1), 0.872); chk("5-2 시아 무게2", ai("rival", 2), 1.493); chk("5-2 거울 무게2", ai("vmir", 2), 1.327)
def same(cw):
    hu = sorted(WHO, key=lambda k: -d(H, CAST[k])); a = sorted(WHO, key=lambda k: -ai(k, cw)); return sum(1 for x, y in zip(hu, a) if x == y)
chk("5-2 일치 무게1", same(1), 4); chk("5-2 일치 무게2", same(2), 1); chk("5-2 일치 무게0", same(0), 6)
chk("5-4 0.9^9", 0.9 ** 9, 0.387); chk("5-4 0.97^9", 0.97 ** 9, 0.760); chk("5-4 0.99^9", 0.99 ** 9, 0.914); chk("5-4 0.9^16", 0.9 ** 16, 0.185); chk("5-4 퀴즈", 0.8 * 0.8, 0.64)
# 평가 점수 합계가 박사의 말과 같은가
for P in (P1, P2, P3, P4, P5, P6):
    J = P["judge"]; sa, sb = sum(J["a"][1]), sum(J["b"][1]); txt = J["result"][0][2]
    good = f"초파리 {sb} : 주판봇 {sa}" in txt; ok &= good
    print(("OK " if good else "XX "), P["no"], "부 평가", sb, ":", sa)
for no, P in zip(range(1, 7), (P1, P2, P3, P4, P5, P6)):
    good = len(MAKE[no]) == 2 and len(P["steps"]) == (1 if no == 6 else 4); ok &= good
    print(("OK " if good else "XX "), no, "부 단계", len(P["steps"]), "· 직접 만들기", len(MAKE[no]))
from collections import Counter
cnt = Counter(f["item"] for f in FAILS); good = cnt == Counter({1: 2, 2: 2, 3: 2, 4: 1, 5: 1}); ok &= good; print(("OK " if good else "XX "), "실패 분포", dict(cnt))
for f in FAILS:
    good = f["opts"][f["ans"]].startswith("①②③④⑤"[f["item"] - 1]); ok &= good
    if not good: print("XX 실패 정답 줄", f["key"])
for P in (P1, P2, P3, P4, P5, P6):
    for st in P["steps"]:
        q = st["quiz"]; good = 0 <= q[2] < len(q[1]); ok &= good
        if not good: print("XX 퀴즈 정답 번호", P["no"], st["id"])
print("전체 통과" if ok else "검산 실패"); sys.exit(0 if ok else 1)
