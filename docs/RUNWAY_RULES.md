# 런웨이 — AI에게 건네는 드로잉 규칙 v1.0

> 구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편 · 1관 마지막 장. 페이지: https://adminmrobo.github.io/drawing_lab_09/runway.html

## 기준선

- 모든 인물은 20대 성인이다. 성인 비율(약 7두신)로 그린다.  
  `All characters are adult women in their twenties, adult proportions of about 7 heads tall.`
- 노출·속옷·몸에 비치는 옷, 특정 신체 부위 강조를 그리지 않는다.  
  `No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.`
- 학교 교복과 학교 옷 이름을 쓰지 않는다. 치마는 무릎 길이 이상.  
  `No school uniforms or school clothing; skirts at knee length or longer.`
- 실존 인물·유명 캐릭터를 닮게 그리지 않는다. 그림 안에 글자·숫자·로고를 넣지 않는다.  
  `Not resembling any real person or famous character; no text, numbers or logos in the image.`

## 하루 · 형태 카드

고정값: 분홍 머리, 정수리 번 정확히 2개, 앞머리 가운데 남색 줄 1개, 큰 파란 눈

1. 헤어를 다섯 축(길이·묶음·정돈·대칭·실루엣)으로 적는다.  
   1세트: `Describe the hair on five axes.`  
   2세트: `Describe the hair on five axes, each 0 to 1 (example values): length, tied, neatness, symmetry, silhouette size. Hero Haru: length 0.5, tied 0.9, neatness 0.8, symmetry 1.0, silhouette 0.7.`
2. 주인공은 군중 평균에서 한두 축을 멀리 둔다.  
   1세트: `The hero stands far from the crowd average on one or two axes.`  
   2세트: `The hero's hair is far from an average hairstyle on one or two axes (here: the two round buns make the silhouette instantly readable).`
3. 실루엣만 봐도 누군지 알아본다.  
   1세트: `Recognizable from the silhouette.`  
   2세트: `Fill the figure in black: the head silhouette alone must identify her.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a casting audition with a director's chair), soft daylight, a few audience silhouettes far in the background. Framing: full body, hair clearly visible.
Character: Haru: woman in her twenties, pink hair with EXACTLY TWO round buns on top and ONE navy streak in the center of the bangs, big blue eyes.
Outfit: white hero jacket with a light blue scarf.
Pose: hero pose: standing tall, facing forward.
PRIORITY DRAWING RULES — follow each one exactly:
1. Describe the hair on five axes, each 0 to 1 (example values): length, tied, neatness, symmetry, silhouette size. Hero Haru: length 0.5, tied 0.9, neatness 0.8, symmetry 1.0, silhouette 0.7.
2. The hero's hair is far from an average hairstyle on one or two axes (here: the two round buns make the silhouette instantly readable).
3. Fill the figure in black: the head silhouette alone must identify her.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 시아 · 표현 카드

고정값: 긴 흑발, 머리 장식 없음, 회색 눈, 작은 은 귀걸이

1. 빌런은 주인공의 축 하나를 뒤집는다.  
   1세트: `The villain flips one of the hero's axes.`  
   2세트: `Villain Sia flips symmetry: her black hair is swept to one side, covering part of one eye (symmetry 0.2), neatness 0.9, length 1.0.`
2. 빛도 역할을 따른다 — 빌런은 아래쪽 차가운 빛.  
   1세트: `Light follows the role.`  
   2세트: `Villain light: cool light from below and behind, deep shadows on the face; the hero would be lit warmly from above.`
3. 윤곽은 날카롭게.  
   1세트: `Sharp outline.`  
   2세트: `Hair tips end in sharp points; the coat collar makes angular shapes.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a casting audition with a director's chair), soft daylight, a few audience silhouettes far in the background. Framing: full body, hair clearly visible.
Character: Sia: woman in her twenties, long jet-black straight hair, no hair accessories, gray eyes, small silver earrings.
Outfit: dark purple long coat with a high collar (villain role).
Pose: villain pose: turned sideways, looking back over the shoulder.
PRIORITY DRAWING RULES — follow each one exactly:
1. Villain Sia flips symmetry: her black hair is swept to one side, covering part of one eye (symmetry 0.2), neatness 0.9, length 1.0.
2. Villain light: cool light from below and behind, deep shadows on the face; the hero would be lit warmly from above.
3. Hair tips end in sharp points; the coat collar makes angular shapes.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 모아 · 마감 카드

고정값: 긴 회갈색 머리, 흰 프릴 머리띠, 왼쪽 귀 위(화면 오른쪽) 흰 리본 1개, 호박색 눈

1. 라이벌은 주인공과 가깝되 한 축만 다르게.  
   1세트: `The rival is close to the hero, with one axis different.`  
   2세트: `Rival Moa: close to the hero on four axes, different only in being tied: a high side ponytail (tied 0.8, side placement), neatness 0.8.`
2. 고정 표지는 배역이 바뀌어도 남긴다.  
   1세트: `Signature marks stay in every role.`  
   2세트: `Every role keeps the signature marks: Moa's white frilled headband and the ribbon on her LEFT side.`
3. 배역 차이는 헤어와 옷의 한두 곳으로만.  
   1세트: `Change only one or two things per role.`  
   2세트: `Each role changes only the hair styling and the jacket; face, eye color and height stay the same.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (a casting audition with a director's chair), soft daylight, a few audience silhouettes far in the background. Framing: full body, hair clearly visible.
Character: Moa: woman in her twenties, long ash-beige hair, white frilled headband, ONE white ribbon over her LEFT ear (viewer's right), amber eyes.
Outfit: olive jacket and long skirt (rival role).
Pose: rival pose: arms crossed, slight smile.
PRIORITY DRAWING RULES — follow each one exactly:
1. Rival Moa: close to the hero on four axes, different only in being tied: a high side ponytail (tied 0.8, side placement), neatness 0.8.
2. Every role keeps the signature marks: Moa's white frilled headband and the ribbon on her LEFT side.
3. Each role changes only the hair styling and the jacket; face, eye color and height stay the same.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

규칙 속 숫자는 모두 예시값입니다.
