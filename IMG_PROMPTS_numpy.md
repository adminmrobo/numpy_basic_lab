# 보면서 배우는 NumPy · 이미지 제작 명세서

그림이 없어도 페이지는 완성돼 있습니다(표지 자리에는 캐릭터 팩 그림이 줄지어 섭니다). 아래 그림을 받아 `assets/img/`에 넣고 `python3 build/build.py`를 다시 돌리면, **있는 그림만** 자동으로 페이지에 걸립니다.

## 1. 그림체와 고정 외형 (모든 그림 공통)

- **그림체:** 16비트 RPG풍 픽셀아트. 가로 1600 이상에서 직접 그린, 픽셀이 작고 촘촘한 그림(얼굴·손·소품이 세밀하게). 작은 그림을 키운 큰 네모 블록 그림은 받지 않습니다.
- **배경:** 낮의 연구실. 흰 벽, 큰 창의 자연광, 밝은 중간 톤. 밤·네온·어두운 배경은 쓰지 않습니다.
- **소품 색:** 보라 `#9b3fb5`, 초록 `#13733a`를 작은 소품(모니터 화면, 배열 블록, 신호등)에만 넣습니다.
- **글자 금지:** 그림 안에 글자·숫자·코드·로고를 넣지 않습니다. 배열은 '색깔 블록 격자'로만 표현합니다.
- **미공개 X1~X3:** 남흑색 실루엣 + 흰 점 눈 + 분홍 볼 + 포인트 소품 하나(X1 분홍 리본, X2 청록 안경 반사, X3 노란 방울). 얼굴·성별·나이를 드러내지 않고, 무섭지 않게 그립니다.
- **참고 그림(함께 올리기):** 캐릭터 팩 `assets/chars/192/`의 `asst_smile`, `sia_smile`, `moa_smile`, `x1_hint`, `x2_hint`, `x3_hint`, `fly_clip`, `robo_smile`, `doc_front`. 표지를 먼저 받아 그림체를 확인한 뒤, 나머지 요청에 표지도 참고 그림으로 함께 올립니다.

**캐릭터 영어 묘사 (프롬프트에 그대로)**

| 키 | 묘사 |
|---|---|
| 박사 | chibi scientist, thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie |
| 조수 하루 | girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans |
| 인턴 시아 | calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron |
| 인턴 모아 | gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt |
| 초파리 연구원 | anthropomorphic fruit fly researcher, black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables, white lab coat over a black vest, black gloves, transparent wings |
| 주판봇 | boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus |
| X1 / X2 / X3 | cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels, one colored accessory only (X1: a pink ribbon / X2: teal glasses glint / X3: a small yellow bell), not scary |

**공통 영어 문장 (모든 프롬프트 맨 앞)**
```
Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
```
**공통 영어 문장 (모든 프롬프트 맨 끝)**
```
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

## 2. 필요한 그림 전체 (만드는 순서)

| 순서 | 파일 이름 (`assets/img/`) | 판 · 크기 | 자리 | 등장 |
|---|---|---|---|---|
| 1 | `cover.webp` | 16:9 · 1920×1080로 받아 1600×900 | 페이지 맨 위 표지 | 9명 모두 |
| 2 | `scene_p1.webp` | 3:2 · 1536×1024로 받아 1200×800 | 1부 머리 | 하루, X1 |
| 3 | `scene_p2.webp` | 〃 | 2부 머리 | 하루, X1 |
| 4 | `scene_p3.webp` | 〃 | 3부 머리 | 하루, X1 |
| 5 | `exam_p3.webp` | 〃 | 3부 끝 초파리 시험 | 초파리, 하루 |
| 6 | `scene_p4.webp` | 〃 | 4부 머리 | 시아, X2 |
| 7 | `scene_p5.webp` | 〃 | 5부 머리 | 시아, X2, 주판봇 |
| 8 | `scene_p6.webp` | 〃 | 6부 머리 | 시아, X2 |
| 9 | `exam_p6.webp` | 〃 | 6부 끝 주판봇 시험 | 주판봇, 시아 |
| 10 | `scene_p7.webp` | 〃 | 7부 머리 | 모아, X3 |
| 11 | `scene_p8.webp` | 〃 | 8부 머리 | 모아, X3 |
| 12 | `exam_p8.webp` | 〃 | 8부 끝 박사 시험 | 박사, 모아 |
| — | `og.webp` | 1200×630 | 공유 미리보기 | 표지에서 잘라 만듦 (새로 그리지 않음) |

받은 뒤 처리(연구실 스킬 18-15-2): 표지는 LANCZOS 1600×900 WebP 220 KB 이하, 장면은 1200×800 WebP 180 KB 이하. `og.webp`는 표지 가운데를 1200×630으로 자릅니다.

---

## 3. 그림별 지시문

각 그림마다 **Genspark에 붙여 넣기** 상자를 통째로 복사하세요. (영어 프롬프트 안에 공통 문장이 이미 들어 있습니다.)

### 3-1. `cover` — 표지: 세 팀의 배열 수업

- 장소: 밝은 연구실. 가운데 커다란 화이트보드 대신 공중에 떠 있는 '색깔 블록 격자'(배열) 세 개
- 은유: 같은 블록 격자가 왼쪽에서 오른쪽으로 갈수록 한 줄 → 표 → 겹친 표(3차원)로 자라난다
- alt: 하루·시아·모아가 미공개 선배 셋에게 배열을 배우고, 초파리 연구원·주판봇·박사가 시험지를 든 연구실 표지

**Genspark에 붙여 넣기 ↓**
```
웹페이지 맨 위에 거는 표지 그림 1장을 만들어 줘.
- 비율 16:9, 가로 1920px 이상
- 그림체는 반드시 16비트 RPG풍 픽셀아트 (가로 1600 이상에서 그린 작고 촘촘한 픽셀로 세밀하게 — 작은 그림을 확대한 큰 네모 블록 금지, 매끈한 일러스트·벡터·수채화·3D 금지)
- 첨부한 참고 이미지의 아홉 캐릭터를 같은 외형으로, 모두 픽셀아트로 등장
- 그림 안에 글자·숫자·로고를 넣지 말 것
- 얼굴과 손은 가장자리에서 떨어진 가운데 영역에, 왼쪽 아래 구석은 밝고 단순하게
아래 영어 프롬프트를 그대로 써 줘.

Website top cover illustration, wide 16:9.
Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene: a bright study corner of the lab with three small study desks in a row. Floating above the desks, a glowing grid of colored blocks grows from left to right: a single row of blocks, then a flat table of blocks, then a stack of two block tables (a 3D array). Mint green and purple blocks light up as if being calculated all at once.
Left desk: girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans, taking eager notes; beside her a cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels, a pink ribbon, pointing at the single row of blocks.
Middle desk: calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron, neatly lining up blocks; beside her a dark navy-black silhouette with two white dot eyes, pink blush and a teal glasses glint, reshaping the table of blocks with one hand.
Right desk: gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt, holding a pink teacup and cheering; beside her a small dark navy-black silhouette with white dot eyes, pink blush and a small yellow bell, multiplying two block tables.
In the background on a slightly raised platform, three examiners holding blank exam sheets: an anthropomorphic fruit fly researcher, black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables, white lab coat over a black vest, black gloves, transparent wings, on the left facing right with a magnifying glass; a boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus, on the right facing left with a confident grin; and in the center a chibi scientist, thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, raising one hand with a small purple sparkle.
Composition: keep every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); keep the bottom-left corner plain, bright and simple; the light falls on the growing block grid.
Mood: curious, warm, friendly rivalry, the first day of class.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-2. `scene_p1` — 1부 배열이란 무엇인가: 복사기와 계산기

- 은유: 왼쪽은 블록 두 개가 통째로 한 번 더 복사되어 줄이 길어지고(리스트), 오른쪽은 블록 두 개가 각각 두 배 크기로 빛난다(배열)
- alt: 하루가 X1이 보여 주는 리스트 복사와 배열 계산의 차이를 보고 놀라는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a lab desk split into two halves. On the left half, a pair of plain gray blocks is copied by a tiny photocopier into a longer row of four gray blocks. On the right half, the same pair of blocks glows mint green and both blocks grow to double size at the same moment.
A cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a pink ribbon stands at the center, gesturing to both halves without speaking.
A girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans, leans in from the right with wide surprised eyes, holding a notebook and pencil.
Composition: faces and hands away from the edges, clean bright background.
Mood: an "aha!" moment.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-3. `scene_p2` — 2부 배열 해부: 상자의 이름표

- 은유: 블록 표에 이름표 세 장(모양, 종류, 크기)이 매달려 있고, 작은 상자에서 넘친 블록이 반대쪽으로 굴러 나온다(넘침)
- alt: 하루가 돋보기로 배열 상자의 이름표를 읽고, X1이 넘쳐 흐르는 작은 상자를 가리키는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a transparent display case on a lab table holds a neat 2-by-3 table of colored blocks. Three blank paper tags hang from the case on strings (tags are blank, no writing). Next to it, a very small box is overflowing: one block pops out of the top and rolls around to the opposite side.
A girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans, examines the blank tags through a magnifying glass with a focused expression.
A cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a pink ribbon points calmly at the overflowing small box.
Composition: faces and hands away from the edges, clean bright background.
Mood: careful inspection, a small surprise.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-4. `scene_p3` — 3부 골라 꺼내기: 손전등 마스크

- 은유: 한 줄 블록 위로 손전등 빛이 비추면 조건을 만족한 블록만 초록으로 빛나 위로 떠오른다
- alt: X1이 비추는 빛에 조건을 넘은 블록만 떠오르고, 하루가 집게로 하나를 집어 드는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a long row of seven blocks of different heights lies on a lab bench. A cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a pink ribbon shines a soft flashlight beam across the row; only the tallest blocks glow mint green and float gently upward, the others stay gray.
A girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans, uses small tweezers to pick up exactly one floating block, with a determined smile.
Composition: faces and hands away from the edges, clean bright background.
Mood: precise, satisfying.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-5. `exam_p3` — 초파리 연구원의 시험: 틀린 곳 찾기

- 은유: 커다란 시험지 위 괄호 모양 블록 하나가 한 겹 더 붙어 있고, 초파리가 돋보기로 그 자리를 짚는다
- alt: 초파리 연구원이 돋보기로 시험지의 틀린 곳을 짚고, 하루가 긴장한 얼굴로 답을 고르는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: an exam room corner of the lab. A large blank exam sheet is pinned to a board; on it, small block grids are drawn, and one grid has an extra bracket-shaped frame around it that does not belong (no writing anywhere).
An anthropomorphic fruit fly researcher, black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables, white lab coat over a black vest, black gloves, transparent wings, stands on a small stool on the left facing right, pointing at the extra frame with a big magnifying glass and a sharp, smug look.
A girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans, stands on the right holding two answer cards (one green, one red, blank), biting her lip in concentration.
Composition: faces and hands away from the edges.
Mood: tense but playful quiz.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-6. `scene_p4` — 4부 모양 바꾸기: 같은 블록, 다른 모양

- 은유: 한 줄로 늘어선 블록 12개가 시아의 손끝에서 4×3 표로 접혀 들어간다. 옆에는 같은 블록으로 만든 3×4 표가 겹쳐 비친다
- alt: 시아가 한 줄 블록을 표 모양으로 접고, X2가 안경을 반짝이며 지켜보는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a long ribbon of twelve colored blocks flows through the air and folds neatly into a 4-by-3 table of blocks, keeping the same color order; a faint ghost of the same blocks arranged as a 3-by-4 table floats behind it.
A calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron, guides the folding blocks with one raised index finger, serious and tidy.
A cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a teal glasses glint watches from the side, glasses sparkling.
Composition: faces and hands away from the edges, clean bright background.
Mood: orderly, satisfying.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-7. `scene_p5` — 5부 한꺼번에 계산하기: 늘어나는 기둥

- 은유: 세로 블록 기둥(2개)과 가로 블록 줄(3개)이 반투명하게 늘어나며 만나 2×3 표가 된다. 주판봇이 아무 모양이나 붙이려다 블록이 튕겨 나간다
- alt: 시아가 브로드캐스팅으로 블록 표가 완성되는 모습에 놀라고, 주판봇이 맞지 않는 블록을 붙이려다 튕겨 나가는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: in the center, a vertical column of two purple blocks and a horizontal row of three green blocks both stretch out as translucent copies and meet to form a glowing 2-by-3 table of blocks.
A calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron, steps back with surprised wide eyes.
A cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a teal glasses glint stands behind the table with a quiet grin.
On the right, a boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, facing left, tries to push a mismatched row of two blocks onto the table; the blocks bounce off with a small spark, the robot looks embarrassed with pink pixel cheeks.
Composition: faces and hands away from the edges.
Mood: wonder and gentle comedy.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-8. `scene_p6` — 6부 요약하기: 눌러서 줄이기

- 은유: 블록 표 위에 커다란 투명 프레스가 위에서 아래로 눌러 열마다 블록 하나씩 남기고, 옆 표는 옆으로 눌려 행마다 하나씩 남는다
- alt: 시아가 하품을 참으며 두 방향으로 눌린 블록 표를 비교하고, X2가 레버를 당기는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: two identical 2-by-3 tables of blocks sit on a lab bench under two clear acrylic presses. The left press pushes down from the top, squashing each column into one taller block (three blocks remain in a row). The right press pushes in from the side, squashing each row into one wider block (two blocks remain in a column).
A cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a teal glasses glint pulls a lever between the presses.
A calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron, covers a small yawn with one hand while comparing the two results with sleepy but attentive eyes.
Composition: faces and hands away from the edges, clean bright background.
Mood: calm, a little sleepy, thoughtful.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-9. `exam_p6` — 주판봇의 시험: 결과 맞히기

- 은유: 주판봇이 거대한 반짝이는 블록 탑(크고 화려한 오답)을 자랑하고, 시아는 작고 정확한 블록 세 개를 조용히 내민다
- alt: 주판봇이 크고 화려한 블록 탑을 내밀고, 시아가 작고 정확한 블록 세 개를 내미는 결과 맞히기 시험 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a quiz desk in the lab. On the right, a boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus, facing left, proudly presents a huge sparkling tower of golden blocks with a confident grin.
On the left, a calm girl maid intern, long straight jet-black hair with side-swept bangs, no headdress, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron, quietly holds out a small tray with exactly three neat mint-green blocks in a row, focused and composed.
Composition: faces and hands away from the edges.
Mood: friendly rivalry, the moment before the answer is revealed.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-10. `scene_p7` — 7부 선형대수: 영수증과 행렬

- 은유: 가로 블록 줄과 세로 블록 줄이 손가락 두 개로 짚혀 교차점에서 하나의 빛나는 블록이 된다(행 × 열 = 한 자리). 탁자에는 영수증처럼 긴 종이(글자 없음)
- alt: 모아가 두 손가락으로 가로줄과 세로줄을 짚어 행렬곱 한 자리를 만들고, X3가 방울을 울리는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a tea table in the lab with a pink teapot and a long blank receipt-like paper strip. Above the table float two block tables: a horizontal row of blocks is highlighted on the left table and a vertical column of blocks on the right table; where they meet, a single bright purple block appears in a third, result table.
A gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt, traces the row with one index finger and the column with the other, eyes sparkling.
A small cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a small yellow bell rings the bell happily.
Composition: faces and hands away from the edges, clean bright background.
Mood: delightful discovery over tea.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-11. `scene_p8` — 8부 실전 정리: 지저분한 센서 기록 청소

- 은유: 일렬 블록 기록 사이사이에 빈 블록(점선 테두리)과 무한히 길게 늘어난 블록이 섞여 있고, 모아가 걸레질로 빈 블록을 걸러 낸다. 옆에는 같은 무늬로 반복되는 주사위(시드 고정)
- alt: 모아가 센서 기록 블록 사이의 빈 값과 고장 값을 걸러 내고, X3가 같은 눈만 나오는 주사위를 굴리는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: a small wall-mounted thermometer sensor with a cable feeds a long row of blue blocks across a bench. Some blocks in the row are empty dashed outlines, and one block is stretched absurdly tall through the ceiling.
A gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt, cheerfully sweeps the empty and stretched blocks aside with a small mop, leaving a clean row of blue blocks.
A small cute solid dark navy-black silhouette with a thin purple rim light, two round white dot eyes, pink blush pixels and a small yellow bell rolls two dice on a tray; both dice show the same pattern of dots as the previous roll drawn faintly beside them.
Composition: faces and hands away from the edges, clean bright background.
Mood: busy, cheerful tidying.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

### 3-12. `exam_p8` — 박사의 종합 시험

- 은유: 박사가 지저분한 블록 기록이 든 상자를 건네고, 모아가 차를 내려놓고 소매를 걷는다. 뒤 칠판(빈 판)에 1~8부를 뜻하는 작은 블록 표 여덟 개
- alt: 박사가 종합 시험 상자를 건네고, 모아가 차를 내려놓고 소매를 걷으며 도전하는 장면

**Genspark에 붙여 넣기 ↓**
```
웹페이지 본문에 넣을 장면 그림 1장. 비율 3:2, 가로 1536px 이상, 16비트 RPG풍 픽셀아트(작고 촘촘한 픽셀), 그림 안 글자·숫자 금지. 첨부한 캐릭터와 같은 외형으로. 아래 영어 프롬프트를 그대로 써 줘.

Art style (required, always): 16-bit RPG style pixel art rendered natively at high resolution with small, dense pixels (NOT a small image blown up into big square blocks), rich detail in faces, hair, hands, clothes and props, bold dark outline, 2-3 tone shading, small highlights; no smooth gradients, no painterly, vector, watercolor or 3D look. Bright daytime laboratory with white walls and large windows, soft natural light. Arrays are shown only as grids of colored blocks. Match the attached reference characters exactly.
Scene, 3:2: on a blank whiteboard in the background, eight small block-grid icons are arranged in a neat row (no writing).
A chibi scientist, thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, hands over a wooden crate full of jumbled blocks (some empty dashed blocks, one stretched block) with a proud smile and a tiny purple sparkle at his fingertips.
A gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt, sets down a pink teacup and rolls up her cardigan sleeves with a determined, cheerful look.
Composition: faces and hands away from the edges.
Mood: final exam, warm encouragement.
No text, no letters, no numbers, no code, no logos, no weapons, no real brands.
```

## 4. 일관성 지침

- 같은 대화에서 고칠 때: `Same characters, same 16-bit pixel-art style and composition. Change only: {고칠 점}. Still pixel art, still no text.`
- 미공개 X1~X3는 끝까지 실루엣입니다. 얼굴 생김새·머리 모양·옷이 보이게 그려졌으면 다시 받습니다.
- 시험 장면의 표정은 '결과 보기 전' 표정입니다(누가 이길지 짐작할 수 없게).
- 표지를 2배로 확대했을 때 얼굴·손·소품이 세밀하지 않고 큰 네모 블록이면 다시 받습니다.

## 5. 넘겨받은 뒤 처리

```bash
python3 - <<'PY'
from PIL import Image; import os
def fit(src, w, h, out, kb):
    im = Image.open(src); W, H = im.size; r = w / h
    if W / H > r: nw = int(H * r); im = im.crop(((W-nw)//2, 0, (W-nw)//2 + nw, H))
    else: nh = int(W / r); im = im.crop((0, (H-nh)//2, W, (H-nh)//2 + nh))
    im = im.convert('RGB').resize((w, h), Image.LANCZOS)
    for q in (90, 86, 82, 78, 74, 70):
        im.save(out, 'WEBP', quality=q, method=6)
        if os.path.getsize(out) <= kb * 1024: break
fit('cover.png', 1600, 900, 'assets/img/cover.webp', 220)
fit('cover.png', 1200, 630, 'assets/img/og.webp', 160)
for k in ['scene_p%d' % i for i in range(1, 9)] + ['exam_p3', 'exam_p6', 'exam_p8']:
    if os.path.exists(k + '.png'): fit(k + '.png', 1200, 800, 'assets/img/%s.webp' % k, 180)
PY
python3 build/build.py      # 있는 그림만 자동으로 걸림
```
그다음 `cover_manifest.json`의 해당 항목 `status`를 `pending` → `ok`로 바꿉니다.
