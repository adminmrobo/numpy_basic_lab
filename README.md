**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 보면서 배우는 NumPy — 하루·시아·모아의 배열 수업

**프로그래밍을 처음 배우는 분을 위한 NumPy 입문 · 8부 · 카드 52장 · 시험 3회**

👉 https://adminmrobo.github.io/numpy_basic_lab/

배열이 움직이는 그림을 보고, 코드를 Colab에 붙여 넣거나 페이지 안에서 바로 실행해(▶ 직접 실행, Pyodide) 봅니다.
카드의 숫자는 모두 빌드할 때 코드를 실제로 실행해서 얻은 값이라, 페이지 설명과 코드 결과가 어긋나지 않습니다.

| 팀 | 부 | 시험 |
|---|---|---|
| 조수 하루 + 미공개 X1 | 1 배열이란 무엇인가 · 2 배열 해부 · 3 골라 꺼내기 | 초파리 연구원 · 틀린 곳 찾기 |
| 인턴 시아 + 미공개 X2 | 4 모양 바꾸기 · 5 한꺼번에 계산하기 · 6 요약하기 | 주판봇 · 결과 맞히기 |
| 인턴 모아 + 미공개 X3 | 7 선형대수 맛보기 · 8 실전 정리 | 박사 · 종합 응용 |

- 부마다 생성형 AI 프롬프트 3종(만들기 · 설명 · **검증**)과 카드마다 'AI에게 물어보기' 프롬프트가 있습니다.
- 마지막 장 **실전 연습장**(`practice/`): 카페 매출 · 센서 정리 · 모양 맞추기 세 장면을 직접 운영합니다. 주소 끝 `#cafe`, `#sensor`, `#shape`로 바로 열립니다.
- 카드마다 주소가 있습니다: `.../#broadcast`, `.../#nan_inf`

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 고치고 다시 만들기
카드는 `build/parts/p1.py` ~ `p8.py`에 부 단위로 들어 있습니다(설명, 코드, 동작 그림 단계, 대사, 시험). 형식은 `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 그림
`IMG_PROMPTS_numpy.md`에 표지·장면·시험 그림 12장의 지시문(16비트 픽셀아트)이 있습니다. 받은 그림을 `assets/img/`에 넣고 다시 빌드하면 **있는 그림만** 자동으로 걸립니다. 그림이 없어도 페이지는 캐릭터 팩 그림으로 완성돼 있습니다.

## 참고와 바로잡음
목차 구성은 Codeflare의 「NumPy Ultimate Cheat Sheet」(30쪽)를 참고했고, 설명·예시·그림은 새로 만들었습니다. 원자료에서 실제 실행과 다른 부분(괄호 겹 수, `np.sort` 설명, 없는 함수 이름, 재현되지 않는 난수 값 등)은 실행 결과로 바로잡아 '틀린 곳 찾기' 시험과 'AI 판단 코너'의 재료로 썼습니다.

---
글 · 안상선 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (주)M-Robo 대표
캐릭터 이름·설정·그림 © 안상선. 예제 숫자는 연습용으로 지어낸 값이며, 주판봇의 대사는 비유일 뿐 투자 권유가 아닙니다.

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.

---

<a id="en"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**An introduction to NumPy for people learning programming for the first time · Part 8 · 52 cards · 3 exams**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.en.html

Watch arrays move, then paste the code into Colab or run it right on the page (▶ Run directly, Pyodide).
Every number on the cards was produced by actually running the code at build time, so the page text and the code output never disagree.

| Team | Part | Exam |
|---|---|---|
| Assistant Haru + Secret X1 | 1 What is an array? · 2 Anatomy of an array · 3 Picking things out | Fruit Fly Researcher · Spot the mistake |
| Intern Sia + Secret X2 | 4 Reshaping · 5 Computing everything at once · 6 Summarizing | AbaBot · Predict the result |
| Intern Moa + Secret X3 | 7 A taste of linear algebra · 8 Putting it all together | The Doctor · Comprehensive application |

- Each part has three generative-AI prompts (create · explain · **verify**), and each card has an 'Ask an AI' prompt.
- The final chapter, **Practice workshop** (`practice/`), lets you run three scenes yourself: café sales, sensor cleanup, and shape matching. They open directly at the URL endings `#cafe`, `#sensor`, `#shape`.
- Each card has its own address: `.../#broadcast`, `.../#nan_inf`

## Language

This series is available in the original Korean and six translated editions.

- To choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto switch: on your first visit to the Korean page, if your browser language is supported, you are moved to that language edition. If you arrive via a translated address, it opens as is.
- Append `?lang=en` (or similar) to the address to open it directly in that language.
- Translated files are named `name.lang-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Editing and rebuilding
The cards are stored by part in `build/parts/p1.py` through `p8.py` (explanations, code, animation steps, dialogue, exams). The format is described in `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Figure
`IMG_PROMPTS_numpy.md` contains the instructions (16-bit pixel art) for 12 images covering the cover, scenes, and exams. Put the images you receive into `assets/img/` and rebuild: **only the images that exist** are attached automatically. Even without them, the page is complete with the character-pack art.

## References and corrections
The table of contents was modeled on Codeflare's "NumPy Ultimate Cheat Sheet" (30 pages); the explanations, examples, and illustrations were newly created. Where the source material differed from actual execution (the number of nested brackets, the description of `np.sort`, nonexistent function names, random values that cannot be reproduced, etc.), the corrections were made based on execution results and used as material for the 'Spot the mistake' exam and the 'AI judgment corner'.

---
Written by Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · CEO, M-Robo Inc.
Character names, settings, and artwork © Ahn Sangsun. Example numbers are made-up values for practice, and AbaBot's lines are analogies only, not investment advice.

---

<a id="zh"></a>

# 边看边学 NumPy——小夏、西娅与茉雅的数组课

**为初学编程的人准备的 NumPy 入门 · 第8部分 · 52张卡片 · 3次测验**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.zh.html

看数组动起来的图，把代码粘贴到 Colab，或直接在页面中运行（▶ 直接运行，Pyodide）。
卡片中的数字都是构建时实际运行代码得到的值，因此页面说明与代码结果不会不一致。

| 团队 | 部 | 测验 |
|---|---|---|
| 助手 Haru + 未公开 X1 | 1 什么是数组 · 2 解剖数组 · 3 挑选取出 | 果蝇研究员 · 找出错误之处 |
| 实习生西娅 + 未公开 X2 | 4 改变形状 · 5 一次性计算 · 6 汇总 | 算盘宝 · 猜结果 |
| 实习生茉雅 + 未公开 X3 | 7 线性代数入门 · 8 实战整理 | 博士 · 综合应用 |

- 每个部分都有3个生成式 AI 提示词（制作 · 说明 · **验证**），每张卡片也有“问问 AI”提示词。
- 最后一章 **实战练习场**（`practice/`）：咖啡店销售额 · 传感器整理 · 形状匹配三个场景，可亲自操作。在地址末尾加上 `#cafe`、`#sensor`、`#shape` 即可直接打开。
- 每张卡片都有地址：`.../#broadcast`、`.../#nan_inf`

## 语言

本系列提供韩文原版和6种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。直接通过译本地址进入则保持原样打开。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 修改并重新构建
卡片按部分分别存放在 `build/parts/p1.py` ~ `p8.py` 中（说明、代码、动作图的步骤、台词、测验）。格式见 `build/CARDS_GUIDE.md`。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 图
`IMG_PROMPTS_numpy.md` 中有封面、场景和测验图共12张的生成指令（16位像素画）。把收到的图片放入 `assets/img/` 后重新构建，**只会自动套用已有的图片**。即使没有图片，页面也已用角色包图片完整呈现。

## 参考与更正
目录结构参考了 Codeflare 的「NumPy Ultimate Cheat Sheet」（30页），说明、示例和图表均为新制作。原始资料中与实际运行不符的部分（括号嵌套数、`np.sort` 的说明、不存在的函数名、无法复现的随机数值等）已通过实际运行结果更正，并用作“找出错误之处”测验和“AI 判断角”的素材。

---
文字 · 安相善（https://adminmrobo.github.io/who_am_i/who_am_i.html）· M-Robo 公司 CEO
角色名称、设定与图片 © 安相善。示例数字为练习用虚构值，算盘宝的台词只是比喻，并非投资建议。

---

<a id="ja"></a>

# Learning NumPy Visually — Haru, Sia, and Moa's Array Class

**プログラミングを初めて学ぶ方のための NumPy 入門 · 8部 · カード52枚 · テスト3回**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ja.html

配列が動く図を見て、コードを Colab に貼り付けるか、ページ内でそのまま実行できます（▶ 直接実行、Pyodide）。
カードの数字はすべてビルド時にコードを実際に実行して得た値なので、ページの説明とコードの結果がずれることはありません。

| チーム | 部 | テスト |
|---|---|---|
| 助手ハル + 未公開 X1 | 1 配列とは何か · 2 配列の解剖 · 3 選んで取り出す | ショウジョウバエ研究員 · 間違いを探す |
| インターンのシア + 未公開 X2 | 4 形を変える · 5 まとめて計算する · 6 要約する | アバボット · 結果を当てる |
| インターンのモア + 未公開 X3 | 7 線形代数の味見 · 8 実践の整理 | 博士 · 総合応用 |

- 各部には生成AIのプロンプト3種（作る · 説明 · **検証**）があり、各カードには「AIに聞く」プロンプトがあります。
- 最後の章 **実践の練習場**（`practice/`）：カフェ売上 · センサー整理 · 形合わせの3つの場面を自分で運営します。アドレスの末尾 `#cafe`、`#sensor`、`#shape` で直接開けます。
- カードごとにアドレスがあります：`.../#broadcast`、`.../#nan_inf`

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のアドレスで入ればそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 直して作り直す
カードは `build/parts/p1.py` ～ `p8.py` に部ごとに入っています（説明、コード、動作の図のステップ、台詞、テスト）。形式は `build/CARDS_GUIDE.md` を参照してください。
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## 図
`IMG_PROMPTS_numpy.md` に、表紙・場面・テストの絵12枚の指示文（16ビットのドット絵）があります。受け取った絵を `assets/img/` に入れて再ビルドすると、**ある絵だけ**が自動で使われます。絵がなくても、ページはキャラクターパックの絵で完成しています。

## 参考と訂正
目次の構成は Codeflare の「NumPy Ultimate Cheat Sheet」（30ページ）を参考にし、説明・例・絵は新しく作りました。元の資料のうち実際の実行と違う部分（括弧の入れ子の数、`np.sort` の説明、存在しない関数名、再現しない乱数の値など）は、実行結果で訂正して「間違いを探す」テストと「AIの判断コーナー」の材料として使いました。

---
文 · 安相善 (https://adminmrobo.github.io/who_am_i/who_am_i.html) · (株)M-Robo 代表
キャラクター名・設定・絵 © 安相善。例題の数字は練習用に作った値で、アバボットの台詞は比喩にすぎず、投資の勧誘ではありません。

---

<a id="uz"></a>

# Ko'rib o'rganing NumPy — Haru, Sia va Moa bilan massivlar darsi

**Dasturlashni yangi boshlaganlar uchun NumPy kirish kursi · 8-qism · 52 ta karta · 3 ta imtihon**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.uz.html

Massivlar harakatini ko'ring, kodni Colab ga qo'yib yoki sahifaning o'zida darhol ishga tushiring (▶ To'g'ridan-to'g'ri ishga tushirish, Pyodide).
Karta raqamlari qurish vaqtida kodni haqiqatan ishga tushirib olingan, shuning uchun sahifadagi izoh va kod natijasi bir-biriga zid kelmaydi.

| Jamoa | -bo‘lim | Imtihon |
|---|---|---|
| Yordamchi Haru + nashr etilmagan X1 | 1 Massiv nima · 2 Massivni ajratish · 3 Tanlab olish | Meva pashshasi tadqiqotchisi · Xatoni topish |
| Stajyor Sia + nashr etilmagan X2 | 4 Shaklni o'zgartirish · 5 Bir yo'la hisoblash · 6 Xulosalash | AbaBot · Natijani top |
| Stajyor Moa + nashr etilmagan X3 | 7 Chiziqli algebraga kirish · 8 Amaliy yakun | Doktor · Yakuniy amaliyot |

- Har bir qismda generativ AI uchun 3 ta prompt (yaratish · tushuntirish · **tekshirish**) va har bir kartada 'AI ga so'rang' prompti bor.
- Oxirgi bob **amaliyot xonasi** (`practice/`): kafe savdosi · datchik tartibi · shaklni moslash uchta vaziyatda o'zingiz ishlaysiz. Manzil oxiriga `#cafe`, `#sensor`, `#shape` qo'shib to'g'ridan-to'g'ri ochiladi.
- Har bir karta o'z manzilga ega: `.../#broadcast`, `.../#nan_inf`

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjima bilan ko'riladi.

- Tanlash: sahifa yuqorisidagi menyudagi 🌐 til tanlovchidan yoki pastki o'ngdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avto o'tish: koreys sahifasiga birinchi marta kirganda, brauzer tili qo'llab-quvvatlansa, shu tildagi sahifaga o'tiladi. Tarjima manzili bilan kirilsa, o'sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl `nom.tilkodi.html` ko'rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tahrirlash va qayta yaratish
Kartalar `build/parts/p1.py` ~ `p8.py` da qism bo'yicha joylashgan (izoh, kod, harakat bosqichlari, dialog, imtihon). Format: `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Rasm
`IMG_PROMPTS_numpy.md` da muqova, sahna va imtihon uchun 12 ta rasm ko'rsatmasi (16-bit piksel art) bor. Olingan rasmlarni `assets/img/` ga joylab qayta yarating — faqat **mavjud rasmlar** avtomatik qo'yiladi. Rasm bo'lmasa ham sahifa xarakter to'plamidagi rasmlar bilan to'liq ishlaydi.

## Manbalar va tuzatishlar
Mundarija tuzilishi Codeflare ning 「NumPy Ultimate Cheat Sheet」 (30 bet) asosida olindi, tushuntirish, misollar va rasmlar yangidan yaratildi. Manba materialdagi haqiqiy ishlashdan farq qiladigan joylar (qavslar soni, `np.sort` izohi, mavjud bo'lmagan funksiya nomlari, takrorlanmaydigan tasodifiy qiymatlar va h.k.) ishga tushirish natijasi bilan tuzatilib, 'Xatoni topish' imtihoni va 'AI hakam' burchagi materiali qilib ishlatildi.

---
Muallif · Ahn Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · M-Robo kompaniyasi rahbari
Xarakter nomlari, sozlamalari va rasmlari © Ahn Sangsun. Misol raqamlari mashq uchun o'ylab topilgan; AbaBot ning gaplari shunchaki o'xshatish, investitsiyaga da'vat emas.

---

<a id="ru"></a>

# NumPy с наблюдением — урок Хару, Сии и Моа

**Введение в NumPy для начинающих программистов · Часть 8 · 52 карточки · 3 экзамена**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.ru.html

Смотрите, как массивы движутся на картинках, и запускайте код: вставьте в Colab или нажмите ▶ Запустить прямо на странице (Pyodide).
Все числа на карточках получены при сборке реальным запуском кода, поэтому описания на странице и результаты кода не расходятся.

| Команда | Часть | Экзамен |
|---|---|---|
| Ассистент Хару + Секрет X1 | 1 Что такое массив · 2 Устройство массива · 3 Выбор и извлечение | Исследователь-дрозофила · Найди ошибку |
| Стажёрка Сия + Секрет X2 | 4 Изменение формы · 5 Вычисления сразу · 6 Сводка | АбаБот · Угадай результат |
| Стажёрка Моа + Секрет X3 | 7 Знакомство с линейной алгеброй · 8 Практическое обобщение | Доктор · Итоговое применение |

- В каждой части есть 3 промпта для генеративного ИИ (создать · объяснить · **проверить**), а на каждой карточке — промпт «Спросить ИИ».
- Последняя глава — **практический полигон** (`practice/`): три сцены — выручка кафе, очистка данных датчика и подбор формы. Открываются по адресам с окончаниями `#cafe`, `#sensor`, `#shape`.
- У каждой карточки есть адрес: `.../#broadcast`, `.../#nan_inf`

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Выбор: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующую версию. Если вы открыли переводную версию по адресу, она откроется как есть.
- Добавьте к адресу `?lang=en` (и т.п.), чтобы открыть сразу на нужном языке.
- Файлы языковых версий называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Исправить и собрать заново
Карточки лежат по частям в `build/parts/p1.py` ~ `p8.py` (описания, код, шаги анимации, реплики, экзамены). Формат — в `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Рисунок
В `IMG_PROMPTS_numpy.md` есть инструкции для 12 иллюстраций (обложка, сцены, картинки экзаменов; пиксель-арт 16 бит). Положите полученные картинки в `assets/img/` и пересоберите — **подключатся только имеющиеся** картинки. Даже без них страница полностью готова с картинками персонажей.

## Ссылки и исправления
Структура оглавления опирается на «NumPy Ultimate Cheat Sheet» Codeflare (30 стр.), а объяснения, примеры и картинки созданы заново. Места, где исходные материалы расходились с реальным запуском (число скобок, описание `np.sort`, несуществующие функции, случайные значения, которые не воспроизводятся), исправлены по результатам запуска и использованы для экзамена «Найди ошибку» и раздела «Суждение ИИ».

---
Текст · Ахн Санседон (https://adminmrobo.github.io/who_am_i/who_am_i.html) · генеральный директор M-Robo
Имена персонажей, сеттинг и иллюстрации © Ахн Санседон. Числа в примерах придуманы для практики; реплики АбаБота — метафоры и не являются инвестиционной рекомендацией.

---

<a id="vi"></a>

# Học NumPy qua hình ảnh — lớp học mảng của Haru, Sia và Moa

**Nhập môn NumPy cho người mới học lập trình · Phần 8 · 52 thẻ · 3 bài kiểm tra**

👉 https://adminmrobo.github.io/numpy_basic_lab/index.vi.html

Xem mảng chuyển động trong hình, dán mã vào Colab hoặc chạy ngay trong trang (▶ Chạy trực tiếp, Pyodide).
Các số trên thẻ đều là kết quả thực sự chạy mã khi build, nên mô tả trên trang và kết quả mã không lệch nhau.

| Đội | Phần | Kiểm tra |
|---|---|---|
| Trợ lý Haru + X1 bí mật | 1 Mảng là gì · 2 Giải phẫu mảng · 3 Lấy ra có chọn lọc | Nhà nghiên cứu Ruồi giấm · Tìm chỗ sai |
| Thực tập sinh Sia + X2 bí mật | 4 Đổi hình dạng · 5 Tính cả mảng cùng lúc · 6 Tóm tắt | AbaBot · Đoán kết quả |
| Thực tập sinh Moa + X3 bí mật | 7 Nếm thử đại số tuyến tính · 8 Tổng hợp thực hành | Tiến sĩ · Ứng dụng tổng hợp |

- Mỗi phần có 3 prompt AI (tạo · giải thích · **kiểm chứng**), và mỗi thẻ có prompt 'Hỏi AI'.
- Chương cuối **Sổ thực hành** (`practice/`): vận hành ba tình huống — doanh thu quán cà phê, xử lý cảm biến, ghép hình dạng. Mở trực tiếp bằng đuôi `#cafe`, `#sensor`, `#shape`.
- Mỗi thẻ có địa chỉ: `.../#broadcast`, `.../#nan_inf`

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn ở hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản dịch tương ứng. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản dịch có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/numpy_basic_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Sửa và build lại
Thẻ nằm theo phần trong `build/parts/p1.py` ~ `p8.py` (giải thích, mã, các bước hình động, lời thoại, kiểm tra). Định dạng xem `build/CARDS_GUIDE.md`.
```bash
pip install -r build/requirements.txt
python3 build/build.py        # 모든 카드 실행 → index.html, assets/all_examples.py (지식 색인도 다시 덧붙임)
python3 build/build.py p5     # 한 부만 시험 → build/_preview/p5.json
```

## Hình
`IMG_PROMPTS_numpy.md` có chỉ dẫn cho 12 hình (bìa, cảnh, kiểm tra; pixel art 16-bit). Đặt hình nhận được vào `assets/img/` rồi build lại thì **chỉ những hình có sẵn** được gắn tự động. Dù chưa có hình, trang vẫn hoàn chỉnh bằng hình trong bộ nhân vật.

## Tham khảo và đính chính
Cấu trúc mục lục tham khảo 「NumPy Ultimate Cheat Sheet」 (30 trang) của Codeflare, còn giải thích, ví dụ và hình minh họa được làm mới. Những chỗ trong tài liệu gốc khác với thực tế chạy (số lượng ngoặc lồng, mô tả `np.sort`, tên hàm không tồn tại, giá trị ngẫu nhiên không tái lập…) đã được đính chính theo kết quả chạy, và dùng làm chất liệu cho bài 'Tìm chỗ sai' và góc 'Phán đoán AI'.

---
Viết bởi An Sangsun (https://adminmrobo.github.io/who_am_i/who_am_i.html) · Giám đốc điều hành M-Robo
Tên nhân vật, thiết lập và hình © An Sangsun. Các số trong ví dụ là số bịa để luyện tập; lời thoại của AbaBot chỉ là phép ẩn dụ, không phải khuyến nghị đầu tư.
