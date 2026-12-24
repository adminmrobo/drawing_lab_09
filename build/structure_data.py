# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
META = dict(repo="drawing_lab_09", series="구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편", short="헤어 캐스팅 편", h1="구조 분해 — 배역의 머리에서 좌표를 꺼낸다",
 desc="완성 그림 6장에서 머리 길이, 묶음, 삐친 끝, 좌우 차이를 재고, 그 값을 문장으로 옮겨 다시 만듭니다.",
 lead="주인공과 빌런의 머리는 길이, 묶음, 정돈, 대칭, 윤곽 다섯 가지로 갈렸습니다. 이번에는 완성 그림에서 그 다섯 가지를 거꾸로 재 봅니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 주황 선은 바깥 윤곽, 초록 원은 묶은 덩어리, 빨간 점은 삐친 끝입니다. 빨간 점이 많을수록 흐트러져 보입니다.",
 note="삐친 끝은 윤곽 밖으로 눈에 띄게 나온 것만 셌습니다. 머리뼈는 얼굴 크기로 짐작한 자리입니다.",
 key=[("ten","바깥 윤곽"),("T","묶은 덩어리"),("con","삐친 끝"),("fold","머리카락 흐름"),("out","머리뼈")],
 guide_en="It is a hairstyle map: gray oval = skull, orange line = only the outer boundary of the whole hair mass (not a strand), green circles = tied buns, blue lines = hair flow, red dots = pointed stray tips sticking out.",foot=FT)
def spec(s,tip,top,chin,bun,lr): return [("길이",f"머리 길이의 {(tip-top)/(chin-top):.1f}배","정수리에서 가장 긴 끝까지입니다."),("묶음",bun,""),("삐친 끝",f"{sum(1 for x in s if x[0]=='dot')}개",""),("좌우",lr,"")]
a=[("ell",308,228,108,164)]+cir(190,132,42)+cir(462,110,50)+P("ten","M310,62 C210,70 170,140 165,250 C175,400 150,500 60,600 C30,680 40,760 100,780","M310,62 C420,70 470,180 480,300 C510,420 560,480 590,640 C595,740 570,820 520,880")+P("fold","M290,95 C230,150 190,260 190,380 C170,520 100,600 80,720","M300,95 C350,140 390,220 380,330 C370,470 300,560 342,660","M430,220 C450,360 520,520 555,700","M285,95 C260,160 265,230 290,285")+dots("con",8,(62,775),(145,670),(345,662),(545,880))
b=[("ell",290,262,128,196)]+P("ten","M310,67 C190,70 130,180 122,300 C108,400 115,470 190,497","M310,67 C430,70 490,200 500,330 C530,420 515,470 440,497")+P("fold","M255,105 C190,150 145,260 150,478","M255,105 C400,120 470,260 482,470","M255,105 C235,170 240,250 270,322","M255,105 C330,130 375,230 385,480")
c=[("ell",270,222,108,146)]+cir(125,165,48)+cir(445,150,62)+P("ten","M270,42 L342,18 L390,60 L480,68 L528,140 L495,180 L520,240 L468,250 L490,308 L430,348","M270,42 L190,70 L120,58 L145,110 L72,195 L118,215 L88,250 L150,262 L135,385 L200,400")+P("fold","M260,105 C200,160 165,230 160,330","M262,105 C250,170 245,230 265,265","M265,105 C320,140 350,190 358,240","M400,150 C450,110 490,130 520,150")+dots("con",8,(342,18),(480,68),(528,140),(520,240),(490,308),(430,350),(120,58),(72,195),(88,250),(135,385))
d=[("ell",285,236,115,181)]+cir(185,105,55)+cir(452,115,68)+P("ten","M290,55 C180,65 130,170 125,300 C120,430 40,560 5,700 L80,822","M290,55 C420,70 480,180 500,300 C560,420 590,600 598,700 C590,800 560,870 510,890")+P("fold","M250,90 C170,150 150,280 165,400 C140,540 70,640 60,760","M255,90 C340,150 370,260 365,380 C330,520 260,600 330,735","M440,220 C470,380 540,520 560,740","M250,90 C215,170 230,250 275,320")+dots("con",8,(95,330),(82,440),(30,585),(8,775),(80,822),(335,738),(565,440),(592,640),(510,893),(530,350))
e=[("ell",290,234,112,169)]+cir(162,140,50)+cir(440,120,58)+P("ten","M320,65 C200,70 150,180 150,300 C130,450 60,580 25,720 C30,800 50,840 70,850","M320,65 C440,80 480,200 490,320 C560,480 598,600 590,720 C590,800 560,860 530,880")+P("fold","M265,90 C190,150 170,300 175,420 C150,560 90,640 70,780","M270,90 C340,150 380,260 380,400 C330,540 300,640 345,715","M440,200 C480,380 550,520 565,760","M265,90 C245,170 255,250 285,300")+dots("con",8,(105,218),(62,600),(150,705),(350,718),(510,205),(55,868),(556,500),(592,790))
f=[("ell",300,243,110,172)]+cir(470,160,55)+P("ten","M310,72 C190,85 140,200 130,300 L85,362 L130,400 L55,500 L120,560 L65,650 L110,680 L30,760 L130,740 C200,640 240,560 270,440","M310,72 C400,80 440,150 460,220 C480,300 500,380 490,412")+P("fold","M285,110 C190,170 160,280 150,400 C130,540 110,640 60,750","M290,110 C250,170 230,260 270,315","M295,110 C360,150 390,230 380,340 C350,420 350,500 370,550","M420,250 C400,300 420,380 440,410")+dots("con",8,(320,35),(85,362),(55,498),(65,650),(30,760),(85,800),(370,552),(490,415),(520,255))
ITEMS=[
dict(id="base",key="st09_base",img="m1_1a",name="평소의 하루 — 위만 묶고 아래는 풀고",lead="다섯 가지 축의 기준이 되는 머리입니다. 뒤의 그림은 모두 이 그림과 견줍니다.",**{"from":("01_audition.html","1부")},
 s=a,n=spec(a,880,62,392,"번 2개","거의 대칭"),
 pr=[("길이와 윤곽","허리 아래까지 부드럽게 내려옵니다.","Length and silhouette: very long, smooth outline that widens gently toward the waist."),("묶음","윗머리만 번 두 개로 묶습니다.","Tied part: two round buns, only the top half is tied, the rest hangs loose."),("정돈","끝이 모여 있습니다.","Tidiness: neat strands, tips gathered into a few smooth points.")],
 fix=("오른쪽 번이 더 크고 높습니다. 고개를 튼 각도를 생각해도 차이가 큽니다.","Both buns have the same size and sit at the same height on the head."),
 to="모아에게 씌우기",who=wig(MOA,"long ash-beige hair, two round buns on top, the rest hanging loose","amber")+CARD,ref="moa_anime_base.png",why="번이 인물의 표지라면, 다른 사람에게 옮겼을 때 하루처럼 보일지도 함께 확인합니다."),
dict(id="bob",key="st09_bob",img="m1_2b",name="단발 하루 — 길이 축만 움직이면",lead="길이가 짧아지고 번까지 사라져, 남색 줄만 하루의 표지로 남았습니다.",**{"from":("01_audition.html","1부")},
 s=b,n=spec(b,497,67,458,"없음","대칭"),
 pr=[("길이와 윤곽","턱 아래에서 끝납니다.","Length and silhouette: straight bob ending just below the chin, clean bell-shaped outline."),("정돈","끝이 가지런합니다.","Tidiness: even blunt ends, no stray hair."),("표지","앞머리 가운데의 남색 줄을 남깁니다.","Identity mark: one thick navy streak down the center of the bangs.")],
 fix=("번이 사라져 멀리서 보면 다른 사람 같습니다. 작은 번을 남기면 알아보기 쉽습니다.","Two small round buns remain on top as her identity mark."),
 g=b+cir(195,95,34)+cir(425,95,34),to="번을 되살린 하루",who=wig(HARU,"pink chin-length bob with navy inner hair, one thick navy streak in the center of the bangs, two small buns","blue")+HOOD,ref="haru_anime_base.png",why="단발에서도 번 두 개가 하루를 알아보게 하는지 봅니다."),
dict(id="villain",key="st09_villain",img="m3_1a",name="빌런 모아 — 삐친 끝이 만드는 긴장",lead="하루처럼 묶었지만 인상은 정반대입니다. 차이는 끝에 있습니다.",**{"from":("03_villain.html","3부")},
 s=c,n=spec(c,400,42,368,"흐트러진 번 2개","화면 오른쪽 번이 더 큼"),
 pr=[("윤곽","바깥 선이 톱니처럼 뾰족합니다.","Silhouette: jagged outline with many sharp pointed tips sticking out in different directions."),("묶음","두 번이 풀리다 만 모습입니다.","Tied part: two messy half-undone buns of different sizes."),("표정","한쪽 입꼬리만 올립니다.","Expression: playful villain smirk, narrowed eyes, head tilted slightly down.")],
 fix=("삐친 끝이 굵기가 비슷해 조금 규칙적으로 보입니다.","Mix a few thick spikes with many thin ones so the messiness looks irregular."),
 to="시아에게 씌우기",who=wig(SIA,"jet-black hair in two messy half-undone buns with sharp pointed stray tips","gray")+APR,ref="sia_anime_base.png",why="차분한 인물도 윤곽만으로 빌런처럼 보이는지 봅니다."),
dict(id="dark",key="st09_dark",img="m4_2a",name="흑화한 하루 — 번은 그대로, 끝만 흐트러지면",lead="번과 남색 줄이 남아 있어 하루인 줄 알 수 있고, 흐트러진 끝이 마음의 변화를 말합니다.",**{"from":("04_darkening.html","4부")},
 s=d,n=spec(d,893,55,417,"번 2개","거의 대칭"),
 pr=[("유지할 것","그 인물의 머리색과 표지를 남깁니다. 모아라면 머리띠입니다.","Keep: her ash-beige hair color and the white frilled headband, so she is still recognizable; no buns, no pink or navy strands."),("바꿀 것","끝을 갈라 흩뜨립니다.","Change: loose, tangled lengths with thin strands drifting away from the outline."),("표정","눈을 반쯤 내리깝니다.","Expression: cold, half-lowered eyes, closed mouth.")],
 fix=("정수리 쪽은 아직 단정합니다. 모아로 옮길 때는 머리띠 밑에서도 가닥이 빠져나오게 해 변화가 이어져 보이게 합니다.","Several strands have slipped out from under the headband."),
 to="모아의 흑화",who=wig(MOA,"long ash-beige hair, tangled and drifting, white frilled headband slightly crooked, no buns","amber")+CARD+", cold expression",ref="moa_anime_base.png",g=[x for x in d if not (x[0]=="path" and x[2]=="T")],why="모아의 표지인 머리띠를 남기고 끝만 흐트러뜨려도 같은 효과가 나는지 봅니다."),
dict(id="black",key="st09_black",img="m4_2b",name="검은 머리 하루 — 구조는 같고 색만 다르다",lead="앞 그림과 뼈대가 거의 같은데 다른 사람처럼 보입니다. 구조도만으로는 전해지지 않는 것이 있다는 뜻입니다.",**{"from":("04_darkening.html","4부")},
 s=e,n=spec(e,880,65,403,"번 2개","거의 대칭")+[("앞 그림과 다른 것","색","길이와 묶음은 거의 같습니다.")],
 pr=[("구조","앞 그림의 머리를 그대로 둡니다.","Structure: very long loose hair, two buns, thin stray tips, same as before."),("색","검은색에 남색 줄 하나입니다.","Color: jet-black hair, one navy streak in the center of the bangs."),("빛","검은 머리에는 푸른 윤기를 조금 넣습니다.","Light: soft bluish highlights so the black hair keeps its volume.")],
 fix=("남색 줄이 검은 머리에 묻혀 표지 구실을 못 합니다.","The navy streak is brighter and clearly different from the black hair."),
 to="줄을 밝게 한 하루",who=wig(HARU,"jet-black very long loose hair with two buns and one bright navy streak in the center of the bangs","blue")+HOOD+", cold expression",ref="haru_anime_base.png",why="색이 바뀌어도 줄 하나로 하루임을 알 수 있는지 봅니다."),
dict(id="lop",key="st09_lop",img="m6_1b",name="번 하나 하루 — 기울어진 윤곽",lead="번이 하나로 줄고 머리가 한쪽으로 쏠리자 불안해 보입니다.",**{"from":("06_failure_lab.html","6부")},
 s=f,n=spec(f,800,72,415,"번 1개",f"왼쪽이 오른쪽보다 {(800-72)/(415-72):.1f}배 긺"),
 pr=[("대칭","한쪽에만 번이 있고 반대쪽이 깁니다.","Symmetry: strongly asymmetric, one bun on the viewer's right, the long loose mass falls only on the viewer's left."),("윤곽","긴 쪽의 끝이 층층이 뾰족합니다.","Silhouette: layered sharp tips on the long side, short and tight on the other side."),("표정","눈을 가늘게 뜹니다.","Expression: suspicious narrow eyes, small closed mouth.")],
 fix=("번이 하나만 남은 까닭이 그림에 없습니다. 풀린 끈 하나면 이야기가 생깁니다.","An untied purple hair ribbon hangs from the side where the other bun used to be."),
 to="시아에게 씌우기",who=wig(SIA,"jet-black hair with a single bun on the viewer's right and a long loose layered mass on the viewer's left","gray")+APR,ref="sia_anime_base.png",why="한쪽으로 쏠린 윤곽이 구조도 없이도 나오는지 비교합니다."),
]
FR = {}
for _i in ITEMS: _i["fr"] = FR.get(_i["id"], "Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture.")
# 결과
OLD = {"villain":("st09_villain_try1","바깥 윤곽을 뜻하던 꺾인 선을 AI가 머리 가닥으로 읽어, 각진 가닥이 허공에 떠 있습니다. ‘이 선은 머리 전체의 경계’라고 설명을 고쳐 다시 만들고 있습니다."),"dark":("st09_dark_try1","모아의 머리에 하루의 번과 분홍·남색 가닥이 섞였습니다. 문장에 하루의 표지를 그대로 적어 둔 탓입니다. 다른 인물로 옮길 때는 구조만 남기고 표지는 바꿔 적어야 합니다.")}
for _i in ITEMS: _i["old"] = OLD.get(_i["id"])

# 보충 결과까지 넣은 정리
_T=' A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'
_N={}
_F={'base': ('B', 'B는 번의 자리와 머리 전체의 윤곽이 구조도와 거의 겹칩니다. 번 두 개를 옮겨도 하루로는 보이지 않습니다. 하루를 알아보게 하는 것은 번보다 분홍색과 앞머리의 남색 줄입니다.'), 'bob': ('B', '단발이 되어도 번 두 개와 남색 줄 덕분에 하루로 보입니다. B는 어깨에 닿는 길이까지 구조도를 따랐고, A는 턱까지 더 짧아졌습니다.'), 'villain': ('A', '두 그림 모두 빌런으로 읽힙니다. A는 가닥이 사방으로 자연스럽게 뻗었습니다. B는 설명을 고쳤는데도 정수리의 윤곽선을 뾰족한 가닥으로 그렸습니다. 꺾인 윤곽선은 가닥으로 읽히기 쉽습니다.'), 'dark': ('A', '이번에는 하루의 표지가 섞이지 않았고 머리띠도 남았습니다. 흐트러진 가닥은 A가 더 많고 멀리 날려 변화가 큽니다. B는 구조도의 윤곽을 따라 비교적 단정합니다.'), 'black': ('=', '검은 머리가 되어도 번과 남색 줄 덕분에 하루로 보입니다. 두 그림의 윤곽과 표정이 거의 같습니다.'), 'lop': ('B', 'B는 한쪽 번과 반대쪽의 뾰족한 머리끝이 구조도의 자리에 놓였습니다. 문장만 넣은 A도 한쪽으로 쏠렸지만 머리끝이 부드럽고, 리본은 번의 반대쪽으로 갔습니다.')}
for _i in ITEMS:
    if _i["id"] in _N: _i["res"]=(_N[_i["id"]][0], _i["res"][1].replace(_T," "+_N[_i["id"]][1]))
    if _i["id"] in _F: _i["res"]=_F[_i["id"]]
    if _i.get("old"): _i["old"]=(_i["old"][0], _i["old"][1].replace("다시 만들고 있습니다","다시 만든 것이 위의 그림입니다"))
META["found"]=['여섯 가지 머리를 견주어 보니', '번의 자리, 단발의 길이, 한쪽으로 쏠린 윤곽은 구조도를 넣은 쪽이 정확했습니다.', '흐트러지고 뻗치는 머리는 문장만 넣은 쪽이 더 자유로웠습니다. 구조도의 선이 오히려 가닥을 얌전하게 붙잡았습니다. 정확함이 필요하면 구조도, 자유로움이 필요하면 문장이라는 뜻입니다.', '인물을 알아보게 하는 것은 하나가 아닙니다. 모양이 바뀌면 색이, 색이 바뀌면 모양이 인물을 붙잡아 줍니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']
