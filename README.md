**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편 — 헤어를 좌표로, 배역을 거리로

연구실이 드라마를 찍습니다. 감독은 박사, 촬영기사는 주판봇, 분장 감독은 초파리, 배우는 하루(주인공)·시아(라이벌)·모아(빌런), 엑스트라 겸 시사회 평가단은 X1·X2·X3입니다. 헤어 하나를 **숫자 다섯 개(길이·묶음·정돈·대칭·실루엣)** 로 적고, 두 헤어의 **거리**로 주인공·빌런·라이벌·엑스트라의 헤어를 설계합니다. 평균·표준편차·가중치 거리·선형 보간·최근접 이웃·k-평균·임베딩을 배역 캐스팅으로 익힙니다.

- 사이트(Pages를 켠 뒤): https://adminmrobo.github.io/drawing_lab_09/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## 구성
| 부 | 파일 | 배우 | 단계 |
|---|---|---|---|
| 목차 | `index.html` | 전원 | 세 줄 요약, 헤어 지도, 편 목록, 전체 흐름, 등장인물, 원리와 출처 |
| 1부 오디션 | `01_audition.html` | 하루·시아·모아 | 다섯 축(벡터) / 거리 / 뒷모습 / 캐릭터 표지 |
| 2부 주인공 캐스팅 | `02_hero.html` | 하루·엑스트라 | 군중 중심(평균) / 주목도(이상치) / 흩어짐으로 나눈 거리 / 실루엣 |
| 3부 빌런 캐스팅 | `03_villain.html` | 모아·시아 | 정반대형 / 거울형과 방향(cos) / 가중치 거리 / 거리 띠 |
| 4부 흑화 장면 | `04_darkening.html` | 하루 | 선형 보간 / 최근접 이웃 / 계단 / 고정값 |
| 5부 AI 캐스팅 디렉터 | `05_ai_director.html` | 전원 | k-평균 / 임베딩 거리 / 한 축 헤어 시트 / 곱셈 확률 |
| 6부 실패 사례 실험실 | `06_failure_lab.html` | 전원 | 진단 순서 + 실패 8종 + 헤어 이름으로 어려 보이는 쏠림 |
| 7부 실전 연습장 | `practice/index.html` | 전원 | 캐스팅 보드 · 흑화 편집실 · 헤어 문장 공방 · 진단 데스크 |

## 원리와 출처
사용자가 모은 헤어 베리에이션 시트·표정 시트 참고 그림과 '앞머리 블록부터 그리는 헤어 10단계' 튜토리얼에서 원리(하나만 바꾸는 시트, 뒷모습 원형 확대, 덩어리 → 가닥)만 가져왔습니다. 참고 그림의 캐릭터·그림·문장은 옮기지 않았고, 유명 작품 캐릭터의 디자인도 쓰지 않았습니다. 다섯 축과 모든 경계값은 원리를 보이기 위한 예시값입니다. 학술 출처는 각 페이지 바닥글에 있습니다.

## 그림
그림 60장(표지 8장 픽셀풍 + 본문 20·직접 만들기 24·실패 8장 애니풍)을 Genspark(gpt-image-2)로 만들어 `assets/img/`에 실었습니다(2026-12-01). 요청문은 `docs/` 의 zip과 `docs/image_requests/`(대화 15개), 파일 이름은 `checklist.csv` 그대로입니다. 요청과 다르게 나온 그림은 `build/img_notes.py`에 실제 모습을 적어 설명(alt)을 맞췄고, 직접 만들기 A·B의 실제 결과도 같은 파일에 기록했습니다. 그림 현황은 `cover_manifest.json`.

## 빌드와 점검
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="en"></a>

# Structure-first drawing lab 09 · Hair Casting — hair as coordinates, roles as distances

The lab shoots a drama. The Doctor directs, Abacus Bot is cinematographer, Fruit Fly is makeup director, the actors are Haru (lead), Sia (rival), and Moa (villain), and the extras, who also form the screening panel, are X1, X2, X3. Write one hairstyle as **five numbers (length, bundling, neatness, symmetry, silhouette)**, and design the lead, villain, rival, and extra hairstyles by their **distances**. We learn mean, standard deviation, weighted distance, linear interpolation, nearest neighbor, k-means, and embeddings through role casting.

- Site (after turning on Pages): https://adminmrobo.github.io/drawing_lab_09/index.en.html
- By Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translations.

- How to choose: pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: when you first visit a Korean page and your browser language is supported, it moves to that language version. If you open a translated address, it opens as is.
- Add `?lang=en` to the end of the address to open it in that language directly.
- Language files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## Contents
| Part | Files | Actors | Step |
|---|---|---|---|
| Contents | `index.html` | Everyone | Three-line summary, hair map, parts list, full flow, characters, principles & sources |
| Part 1 Audition | `01_audition.html` | Haru · Sia · Moa | Five axes (vector) / distance / back view / character cover |
| Part 2 Lead casting | `02_hero.html` | Haru · extras | Crowd center (mean) / prominence (outliers) / distance split by spread / silhouette |
| Part 3 Villain casting | `03_villain.html` | Moa · Sia | Opposite type / mirror type with direction (cos) / weighted distance / distance band |
| Part 4 Darkening scene | `04_darkening.html` | Haru | Linear interpolation / nearest neighbor / steps / fixed values |
| Part 5 AI casting director | `05_ai_director.html` | Everyone | k-means / embedding distance / one-axis hair sheet / product of probabilities |
| Part 6 Failure case lab | `06_failure_lab.html` | Everyone | Diagnostic order + eight failures + looks-too-young skew from hair names |
| Part 7 Practice room | `practice/index.html` | Everyone | Casting board · darkening editor · hair sentence workshop · diagnostic desk |

## Principles and sources
The principles (a sheet that changes just one thing, back-view circle enlargement, mass → strands) come from reference images of hair variation sheets and expression sheets the user collected, and from the tutorial 'Hair in 10 steps, starting from the bangs block'. The reference images' characters, drawings, and sentences were not used, nor were designs of famous characters. The five axes and all boundary values are example values to show the principles. Academic sources are in each page's footer.

## Figure
This commit adds 60 images (8 pixel-style cover images, 20 body images, 24 hands-on images, and 8 anime-style failure images) generated with Genspark (gpt-image-2) and placed in `assets/img/` (2026-12-01). The request texts are in the zip under `docs/` and in `docs/image_requests/` (15 conversations); file names follow `checklist.csv` exactly. Where an image differs from its request, `build/img_notes.py` records what it actually shows so the alt text matches. The actual results of hands-on A and B are also logged in that file. Image status is in `cover_manifest.json`.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

The character names, settings, and images belong to the copyright holder, Ahn Sangsun, and may not be used without permission. Character images: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="zh"></a>

# 结构先画 研究室 09 · 发型选角篇 — 发型用坐标表示，角色用距离安排

研究室在拍电视剧。导演是博士，摄影师是算盘宝，化妆指导是果蝇，演员是 Haru（主角）·Sia（竞争对手）·Moa（反派），群众演员兼试映评审是 X1·X2·X3。把一个发型用**五个数字（长度·束起·整齐·对称·轮廓）**记录，用两个发型的**距离**设计主角·反派·配角·群众演员的发型。用平均·标准差·加权距离·线性插值·最近邻·k-均值·嵌入来学习角色选角。

- 网站（开启 Pages 后）：https://adminmrobo.github.io/drawing_lab_09/index.zh.html
- 作者 · 安相善（M-Robo 公司 CEO） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列提供韩语原版与 6 种外语版本。

- 选择方法：点击页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅进行选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为支持的语言，会自动切换到该语言版本。若以翻译版地址进入，则直接打开。
- 在网址末尾加上 `?lang=en` 这样的参数即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## 结构
| 部 | 文件 | 演员 | 步骤 |
|---|---|---|---|
| 目录 | `index.html` | 全体 | 三行摘要、发型地图、篇目、整体流程、登场人物、原理与出处 |
| 第1部 试镜 | `01_audition.html` | Haru·Sia·Moa | 五个轴（向量） / 距离 / 背影 / 角色封面 |
| 第2部 主角选角 | `02_hero.html` | Haru·群众演员 | 群众中心（平均） / 显眼度（离群值） / 以分散度划分的距离 / 轮廓 |
| 第3部 反派选角 | `03_villain.html` | Moa·Sia | 相反型 / 镜像型与方向(cos) / 加权距离 / 距离带 |
| 第4部 黑化镜头 | `04_darkening.html` | Haru | 线性插值 / 最近邻 / 阶梯 / 固定值 |
| 第5部 AI 选角导演 | `05_ai_director.html` | 全体 | k-均值 / 嵌入距离 / 单轴发型表 / 乘法概率 |
| 第6部 失败案例实验室 | `06_failure_lab.html` | 全体 | 诊断顺序 + 八种失败 + 发型名称造成的显得年轻倾向 |
| 第7部 实战练习场 | `practice/index.html` | 全体 | 选角板 · 黑化剪辑室 · 发型提示语工坊 · 诊断台 |

## 原理与出处
参考了用户收集的发型变体表·表情表参考图，以及“从刘海块开始画发型的 10 步”教程中的原理（只改一个的表、背影圆形放大、体块→发丝）。参考图中的角色·画风·文字没有引用，也没有使用知名作品角色的设计。五个轴与所有边界值都是为说明原理的示例值。学术出处见各页页脚。

## 图
本批60张图（封面8张像素风 + 正文20张、动手制作24张、失败8张动漫风）已用 Genspark（gpt-image-2）生成，并放入 `assets/img/`（2026-12-01）。请求文本见 `docs/` 中的 zip 和 `docs/image_requests/`（15组对话），文件名与 `checklist.csv` 保持一致。与请求不同的图片，已在 `build/img_notes.py` 中记录实际画面，并据此修正说明（alt）；动手制作 A、B 的实际结果也记录在同一文件中。图片现状见 `cover_manifest.json`。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

角色名称、设定与图像的版权归作者安相善（Ahn Sangsun）所有，未经许可不得使用。角色图像：[fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="ja"></a>

# 構造からまず描く 研究室09 · ヘアキャスティング編 — ヘアを座標に、配役を距離に

研究室がドラマを撮ります。監督は博士、撮影技師はアバボット、ヘア担当はショウジョウバエ、俳優はハル（主人公）・シア（ライバル）・モア（悪役）、エキストラ兼試写会の審査員はX1・X2・X3です。ヘア1つを**数字5つ（長さ・束ね・整い・対称・シルエット）**で書き、2つのヘアの**距離**で主人公・悪役・ライバル・エキストラのヘアを設計します。平均・標準偏差・重み付き距離・線形補間・最近傍・k-平均・埋め込みを、配役のキャスティングで学びます。

- サイト（Pagesを有効にした後）: https://adminmrobo.github.io/drawing_lab_09/index.ja.html
- 著 · 安相善（(株)M-Robo 代表） · [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6言語で読めます。

- 選び方：画面上部のメニューにある🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## 構成
| 部 | ファイル | 俳優 | 段階 |
|---|---|---|---|
| 目次 | `index.html` | 全員 | 3行要約、ヘアマップ、編の一覧、全体の流れ、登場人物、原理と出典 |
| 第1部 オーディション | `01_audition.html` | ハル・シア・モア | 5つの軸（ベクトル） / 距離 / 後ろ姿 / キャラクターの表紙 |
| 第2部 主人公のキャスティング | `02_hero.html` | ハル・エキストラ | 群衆の中心（平均） / 注目度（外れ値） / ばらつきで分けた距離 / シルエット |
| 第3部 悪役のキャスティング | `03_villain.html` | モア・シア | 正反対型 / 鏡像型と方向（cos） / 重み付き距離 / 距離帯 |
| 第4部 黒化シーン | `04_darkening.html` | ハル | 線形補間 / 最近傍 / 階段 / 固定値 |
| 第5部 AIキャスティングディレクター | `05_ai_director.html` | 全員 | k-平均 / 埋め込みの距離 / 1軸のヘアシート / 掛け算の確率 |
| 第6部 失敗事例の実験室 | `06_failure_lab.html` | 全員 | 診断の順序 + 失敗8種 + ヘアの名前で若く見えてしまう偏り |
| 第7部 実践練習場 | `practice/index.html` | 全員 | キャスティングボード · 黒化編集室 · ヘア文章工房 · 診断デスク |

## 原理と出典
ユーザーが集めたヘアバリエーションシート・表情シートの参考画像と、「前髪ブロックから描くヘア10段階」のチュートリアルから原理（1つだけ変えるシート、後ろ姿の円形拡大、塊→毛束）のみを取り入れました。参考画像のキャラクター・絵・文章は写していませんし、有名作品のキャラクターのデザインも使っていません。5つの軸とすべての境界値は、原理を示すための例示値です。学術的な出典は各ページの末尾にあります。

## 図
60枚の画像（表紙8枚・ピクセル風、本文20枚・自分で作る24枚、失敗8枚・アニメ風）を Genspark（gpt-image-2）で作成し、`assets/img/` に掲載しました（2026-12-01）。依頼文は `docs/` の zip と `docs/image_requests/`（会話15件）、ファイル名は `checklist.csv` のとおりです。依頼と違う出来になった画像は `build/img_notes.py` に実際の様子を書き、説明（alt）を合わせました。自分で作る A・B の実際の結果も同じファイルに記録しています。画像の現状は `cover_manifest.json`。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

キャラクターの名前・設定・絵は、著作権者の安尚善（アン・サンソン）の許可なく使用できません。キャラクター画像: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions)。

---

<a id="uz"></a>

# Avval tuzilmani chizing · Laboratoriya 09 · Soch casting qismi — sochni koordinata, rolni masofa bilan

Laboratoriya drama suratga oladi. Rejissyor — Doktor, operator — AbaBot, grim rejissyori — Meva pashshasi, aktyorlar — Haru (bosh qahramon), Sia (raqib), Moa (antagonist), statistlar va tomoshabin baholovchilari — X1, X2, X3. Bitta sochni **besh son (uzunlik·bog‘lam·tartib·simmetriya·siluet)** bilan yozib, ikki soch orasidagi **masofa** bilan bosh qahramon, antagonist, raqib va statistlarning sochini loyihalaysiz. O‘rtacha, standart og‘ish, og‘irlikli masofa, chiziqli interpolyatsiya, eng yaqin qo‘shni, k-o‘rtacha va embedding rol casting orqali o‘rganiladi.

- Sayt (Pages yoqilgandan keyin): https://adminmrobo.github.io/drawing_lab_09/index.uz.html
- Muallif · Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda ko‘rilishi mumkin.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi variantga o‘tadi. Tarjima manzili orqali kirsangiz, o‘shanday ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida bo‘ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## Tarkib
| Qism | Fayllar | Aktyorlar | Bosqich |
|---|---|---|---|
| Mundarija | `index.html` | Hammasi | Uch qatorli xulosa, soch xaritasi, qismlar ro‘yxati, umumiy oqim, personajlar, prinsip va manba |
| 1-qism Sinov | `01_audition.html` | Haru · Sia · Moa | Besh o‘q (vektor) / masofa / orqa ko‘rinish / belgi |
| 2-qism Bosh qahramon casting | `02_hero.html` | Haru · statistlar | Olomon markazi (o‘rtacha) / diqqat (chetga chiqish) / tarqoqlik bo‘yicha masofa / siluet |
| 3-qism Antagonist casting | `03_villain.html` | Moa · Sia | Teskari tip / oynali tip va yo‘nalish (cos) / og‘irlikli masofa / masofa zonasi |
| 4-qism Qorayish kadri | `04_darkening.html` | Haru | Chiziqli interpolyatsiya / eng yaqin qo‘shni / zinapoya / qat’iy qiymat |
| 5-qism AI casting direktori | `05_ai_director.html` | Hammasi | k-o‘rtacha / embedding masofasi / bir o‘q soch varagi / ko‘paytirma ehtimoli |
| 6-qism Xato holatlari laboratoriyasi | `06_failure_lab.html` | Hammasi | Tashxis tartibi + 8 xil xato + soch nomi bilan yosh kichik ko‘rinishi |
| 7-qism amaliy mashg‘ulot maydoni | `practice/index.html` | Hammasi | Casting taxtasi · qorayish tahrirxonasi · soch matni ustaxonasi · tashxis stoli |

## Prinsip va manba
Foydalanuvchi yig‘gan soch variatsiyasi varaqlari va ifoda varaqlari hamda “old soch blokidan boshlab soch chizish — 10 bosqich” darsligidan faqat prinsip (bittasini o‘zgartirish varag‘i, orqa ko‘rinishni katta doira bilan ko‘rsatish, hajm → tola) olingan. Manba rasmlarning personajlari, uslubi va matni ko‘chirilmagan, mashhur asar personajlarining dizayni ham ishlatilmagan. Besh o‘q va barcha chegaraviy qiymatlar prinsipni ko‘rsatish uchun misol qiymatlar. Akademik manbalar har bir sahifa pastki qismida.

## Rasm
60 ta rasm (muqova uchun 8 ta piksel uslubidagi, matn uchun 20 ta, «o'zing yasa» uchun 24 ta, muvaffaqiyatsiz holatlar uchun 8 ta anime uslubidagi) Genspark (gpt-image-2) yordamida yaratilib, `assets/img/` ga joylandi (2026-12-01). So'rov matnlari `docs/` dagi zip va `docs/image_requests/` (15 ta suhbat) da, fayl nomlari `checklist.csv` dagidek. So'rovdan farq qilgan rasmlar `build/img_notes.py` da haqiqiy ko'rinishi bilan izohlangan (alt matni shunga moslangan); «o'zing yasa» A va B ning haqiqiy natijalari ham shu faylda qayd etilgan. Rasmlar holati: `cover_manifest.json`.

## Qurish va tekshirish
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas. Qahramon rasmi: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="ru"></a>

# Лаборатория рисования по структуре 09 · Выпуск о кастинге причёсок — причёска как координаты, роль как расстояние

Лаборатория снимает сериал. Режиссёр — Доктор, оператор — бухгалтер-бот, гример — дрозофила, актёры — Хару (главная героиня), Сия (соперница) и Моа (злодейка), статисты и члены экспертной группы на показе — X1, X2, X3. Причёску записываем **пятью числами (длина, собранность, аккуратность, симметрия, силуэт)**, а причёски главной героини, злодея, соперницы и статистов проектируем через **расстояния** между ними. Через кастинг роли осваиваем среднее, стандартное отклонение, взвешенное расстояние, линейную интерполяцию, ближайшего соседа, k-means и эмбеддинги.

- Сайт (после включения Pages): https://adminmrobo.github.io/drawing_lab_09/index.ru.html
- Автор · Ан Сансун (генеральный директор M-Robo) · [о себе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке и на 6 языках перевода.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоперевод: при первом заходе на корейскую страницу, если язык браузера поддерживается, переход на перевод происходит автоматически. Если вы открыли адрес перевода, он откроется как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть нужный язык.
- Имена файлов переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## Структура
| Часть | Файлы | Актёры | Шаги |
|---|---|---|---|
| Оглавление | `index.html` | Все | Три строки итогов, карта причёсок, список частей, общая схема, персонажи, принципы и источники |
| Часть 1. Пробы | `01_audition.html` | Хару · Сия · Моа | Пять осей (вектор) / расстояние / вид сзади / обложка персонажа |
| Часть 2. Кастинг главной героини | `02_hero.html` | Хару · статисты | Центр толпы (среднее) / заметность (выбросы) / разброс с учётом дистанции / силуэт |
| Часть 3. Кастинг злодея | `03_villain.html` | Моа · Сия | Противоположный тип / зеркальный тип и направление (cos) / взвешенное расстояние / полоса расстояний |
| Часть 4. Сцена затемнения | `04_darkening.html` | Хару | Линейная интерполяция / ближайший сосед / ступенька / фиксированные значения |
| Часть 5. ИИ-режиссёр кастинга | `05_ai_director.html` | Все | k-means / расстояние эмбеддингов / лист одной оси / умножение вероятностей |
| Часть 6. Лаборатория разбора провалов | `06_failure_lab.html` | Все | Порядок диагностики + 8 видов провалов + смещение «выглядит моложе» из-за имени причёски |
| Часть 7. Практикум | `practice/index.html` | Все | Доска кастинга · монтажная затемнения · мастерская причёсок · диагностический стол |

## Принципы и источники
Из собранных пользователем листов вариаций причёсок и листов выражений и из учебника «10 шагов рисования причёски с блока чёлки» взяты только принципы (лист с меняющейся одной осью, круг с показом сзади, порядок «масса → пряди»). Персонажи, картинки и фразы из референсов не переносились, дизайн известных персонажей не используется. Все пять осей и границы — примерные значения, чтобы показать принцип. Академические источники — в подвале каждой страницы.

## Рисунок
Всего 60 иллюстраций (8 обложек в пиксельном стиле, 20 для основного текста, 24 для «Сделай сам» и 8 в аниме-стиле для «Ошибок») созданы в Genspark (gpt-image-2) и размещены в `assets/img/` (2026-12-01). Тексты запросов — в zip-архиве в `docs/` и в `docs/image_requests/` (15 диалогов); имена файлов — как в `checklist.csv`. Там, где иллюстрация отличается от запроса, фактическое содержимое записано в `build/img_notes.py`, и описания (alt) приведены в соответствие. Реальные результаты «Сделай сам» A и B тоже записаны в этом файле. Текущее состояние иллюстраций — в `cover_manifest.json`.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

Имена, настройки и изображения персонажей не могут использоваться без разрешения их автора Ан Сансуна. Изображения персонажей: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

---

<a id="vi"></a>

# Vẽ cấu trúc trước · Phòng thí nghiệm 09 · Phần casting tóc — tóc thành tọa độ, vai diễn thành khoảng cách

Phòng thí nghiệm quay một bộ phim. Đạo diễn là Tiến sĩ, quay phim là AbaBot, trang điểm là Ruồi giấm, diễn viên là Haru (nhân vật chính), Sia (đối thủ), Moa (phản diện), quần chúng kiêm hội đồng suất chiếu thử là X1·X2·X3. Mô tả một kiểu tóc bằng **năm con số (độ dài·buộc·gọn gàng·đối xứng·silhouette)**, rồi thiết kế tóc của nhân vật chính, phản diện, đối thủ và quần chúng bằng **khoảng cách** giữa các kiểu tóc. Học trung bình, độ lệch chuẩn, khoảng cách có trọng số, nội suy tuyến tính, láng giềng gần nhất, k-means và embedding qua việc casting vai diễn.

- Trang web (sau khi bật Pages): https://adminmrobo.github.io/drawing_lab_09/index.vi.html
- Tác giả · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì chuyển sang bản dịch đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_09/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc
| Phần | Tệp | Diễn viên | Bước |
|---|---|---|---|
| Mục lục | `index.html` | Tất cả | Tóm tắt ba dòng, bản đồ tóc, danh sách phần, luồng tổng thể, nhân vật, nguyên lý và nguồn |
| Phần 1 Buổi thử vai | `01_audition.html` | Haru·Sia·Moa | Năm trục (vector) / khoảng cách / cận cảnh sau lưng / dấu hiệu nhân vật |
| Phần 2 Casting nhân vật chính | `02_hero.html` | Haru·quần chúng | Tâm đám đông (trung bình) / độ nổi bật (ngoại lai) / khoảng cách theo độ phân tán / silhouette |
| Phần 3 Casting phản diện | `03_villain.html` | Moa·Sia | Kiểu đối lập / kiểu gương và hướng (cos) / khoảng cách có trọng số / dải khoảng cách |
| Phần 4 Cảnh đen hóa | `04_darkening.html` | Haru | Nội suy tuyến tính / láng giềng gần nhất / bậc thang / giá trị cố định |
| Phần 5 Đạo diễn casting AI | `05_ai_director.html` | Tất cả | k-means / khoảng cách embedding / sheet tóc một trục / xác suất nhân |
| Phần 6 Phòng thí nghiệm thất bại | `06_failure_lab.html` | Tất cả | Thứ tự chẩn đoán + tám lỗi + thiên hướng trông trẻ theo tên kiểu tóc |
| Phần 7 Phòng thực hành | `practice/index.html` | Tất cả | Bảng casting · phòng biên tập đen hóa · xưởng câu tóc · bàn chẩn đoán |

## Nguyên lý và nguồn
Chỉ lấy nguyên lý (sheet một trục, cận cảnh sau lưng, khối → sợi) từ ảnh tham khảo sheet biến thể tóc và sheet biểu cảm do người dùng tập hợp và hướng dẫn '10 bước vẽ tóc bắt đầu từ khối mái'. Không chép nhân vật, hình vẽ hay câu chữ của ảnh tham khảo, và không dùng thiết kế nhân vật nổi tiếng. Năm trục và mọi giá trị ngưỡng là giá trị ví dụ để trình bày nguyên lý. Nguồn học thuật nằm ở chân trang từng phần.

## Hình
Đã tạo 60 hình (8 ảnh bìa phong cách pixel + 20 ảnh nội dung, 24 ảnh tự làm, 8 ảnh thất bại theo phong cách anime) bằng Genspark (gpt-image-2) và đưa vào `assets/img/` (ngày 2026-12-01). Lời nhắc nằm trong zip ở `docs/` và `docs/image_requests/` (15 cuộc hội thoại); tên tệp giữ nguyên như `checklist.csv`. Những hình khác với yêu cầu đã được ghi lại mô tả thực tế trong `build/img_notes.py` để khớp phần mô tả (alt); kết quả thực tế của tự làm A và B cũng được ghi trong cùng tệp. Tình trạng hình xem ở `cover_manifest.json`.

## Build và kiểm tra
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산 (js_hair.js 좌표와 대조)
python3 build/make_og.py         # 공유 미리보기
python3 build/make_requests.py   # 그림 요청 꾸러미
python3 build/check_pages.py     # 390px·1280px 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
```

Tên nhân vật, thiết lập và hình ảnh thuộc quyền của tác giả Ahn Sangsun, không được sử dụng nếu không có sự cho phép. Hình nhân vật: [fruitfly-lab-expressions](https://github.com/adminmrobo/fruitfly-lab-expressions).

## 마지막 장 · 런웨이 — AI에게 건네는 드로잉 규칙 (2026-12-05)

- `runway.html` — 하루(형태)·시아(표현)·모아(마감)가 이 편의 원리를 규칙 카드 3줄씩으로 AI에게 건네고, 규칙 그대로(1세트)와 보강판(2세트)을 그려 X1·X2·X3·작화선생이 심사한 뒤 최종 프롬프트를 독자에게 넘기는 1관 공통 장.
- 다시 만들기: `python3 build/runway.py` (원본 `build/runway_series.json`, 규칙 묶음 `docs/runway_rules.json`·`docs/RUNWAY_RULES.md`, 그림 요청문 `docs/runway_jobs.jsonl`). build.py로 목차를 다시 만든 뒤에는 한 번 더 돌린다.
- 1관 통합 드로잉 규칙서: https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/runway_all.html
- 외국어판: `runway.en.html` 등 6개 언어(원본 `build/runway_i18n.json`, 화면 글 `build/runway_ui.py`). 심사 결과는 `build/runway_series.json`의 judging·comments·final·actual.

## 구조 분해 페이지
완성 그림 6장을 구조로 분해해 겹쳐 보고, 프롬프트로 옮겨 다시 만드는 페이지: `structure.html` (`python3 build/structure_page.py`로 생성, `build.py`를 다시 돌린 뒤에는 이 파일도 다시 실행)
