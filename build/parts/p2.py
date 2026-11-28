PART = dict(
    no=2, key="anatomy", title="배열 해부", sub="모양 · 차원 · 자료형 · 메모리",
    learner="asst", mentor="x1",
    map="1부 배열 만들기 → <b>배열의 속성 읽기</b> → 3부에서 원하는 값만 꺼냅니다",
    situation="받은 데이터 파일이 '몇 행 몇 열'인지 모르면 계산을 시작할 수 있을까요?",
    principle="배열은 숫자를 담은 상자이고, 상자에는 이름표가 붙어 있어요. 모양(몇 행 몇 열), 차원(몇 겹), 개수, 그리고 숫자의 종류(정수인지 소수인지, 몇 바이트인지)입니다. "
              "계산이 이상하게 나오면 열에 아홉은 이 이름표에 답이 있어요.",
    work="데이터를 받으면 제일 먼저 모양과 자료형을 확인합니다. 오류 메시지의 대부분이 '모양이 안 맞는다'와 '종류가 안 맞는다'예요.",
    talk=[
        ("doc", "board", "배열을 받으면 먼저 이름표부터 읽어요. 모양, 차원, 종류."),
        ("asst", "firm", "X1 선배, 이름표 읽는 법 보여 주세요!"),
        ("x1", "hint", "(…스윽)"),
    ],
    wrap="계산이 이상하면 먼저 이름표(shape·dtype)를 읽으세요. 127 + 1이 −128이 되는 것도 이름표에 답이 있었어요.",
    prompts=[
        dict(kind="만들기", text="NumPy 배열 a를 받았을 때 모양, 차원 수, 원소 개수, 자료형, 전체 메모리 크기를 한 번에 출력하는 함수 describe(a)를 짜 주세요. 입문자용으로 주석을 달아 주세요."),
        dict(kind="설명", text="np.array([1.9, -2.9]).astype(np.int32) 의 결과가 [1, -2]가 되는 이유를, 반올림과 '0 쪽으로 자르기'의 차이를 비교해 설명해 주세요."),
        dict(kind="검증", text="'np.int8에 127을 넣고 1을 더하면 128이 된다'는 문장이 맞는지 확인해 주세요. 직접 실행할 수 없다면 그렇다고 밝히고, 확인할 수 있는 코드를 함께 주세요."),
    ],
    quiz=[
        dict(q="np.array([[1, 2, 3], [4, 5, 6]]) 의 shape는?", o=["(3, 2)", "(2, 3)", "(6,)", "2"], a=1,
             why="행 2개, 열 3개라서 (2, 3)입니다. 행이 먼저예요."),
        dict(q="소수 배열 [1.9, -2.9]를 정수(int32)로 바꾸면?", o=["[2, -3]", "[1, -2]", "[2, -2]", "[1, -3]"], a=1,
             why="반올림이 아니라 소수 부분을 버립니다(0 쪽으로 자르기)."),
    ],
)

CARDS = [
dict(
    id="shape_ndim_size", cmd="a.shape · a.ndim · a.size", title="모양 · 차원 · 개수",
    desc="shape는 각 방향의 길이를 괄호로 묶은 것, ndim은 방향(축)의 수, size는 원소 전체 개수입니다. "
         "2×3 표라면 shape는 (2, 3), ndim은 2, size는 2 × 3 = 6이에요.",
    code='''import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(a.shape)   # (행, 열)
print(a.ndim)    # 축의 수
print(a.size)    # 원소 개수''',
    steps=[
        ("배열 a", "행이 {a.shape[0]}개, 열이 {a.shape[1]}개인 표예요.", ["a"]),
        ("shape", "세로(축 0) 길이 {a.shape[0]}, 가로(축 1) 길이 {a.shape[1]} → {a.shape}", ["a.shape"]),
        ("ndim · size", "축은 {a.ndim}개, 원소는 {a.shape[0]} × {a.shape[1]} = {a.size}개입니다.", ["a.ndim", "a.size"]),
    ],
    talk=[("asst", "report", "shape를 곱하면 size가 나오네요. 2 × 3 = 6.")],
    tip="np.shape(a), np.ndim(a), np.size(a)처럼 함수로 불러도 같은 값이에요.",
),
dict(
    id="dtype_bytes", cmd="a.dtype · a.itemsize · a.nbytes", title="숫자의 종류와 메모리",
    desc="dtype은 원소 하나의 종류입니다. int32는 '32비트(4바이트) 정수'라는 뜻이에요. itemsize는 원소 하나의 바이트 수, "
         "nbytes는 전체 바이트 수(개수 × 하나 크기)입니다. 같은 데이터라도 종류를 작게 고르면 메모리를 덜 씁니다.",
    code='''import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)
print(a.dtype)      # 원소의 종류
print(a.itemsize)   # 원소 하나의 바이트
print(a.nbytes)     # 전체 바이트

b = a.astype(np.int64)
print(b.itemsize, b.nbytes)''',
    steps=[
        ("int32 배열", "원소 6개, 각각 {a.itemsize}바이트 → 전체 {a.nbytes}바이트", ["a", "a.dtype"]),
        ("int64로 바꾸면", "원소 하나가 {b.itemsize}바이트가 되어 전체 {b.nbytes}바이트, 두 배입니다.", ["b.dtype", "b.nbytes"]),
    ],
    math=dict(q="nbytes는 어떻게 계산돼요?", school="곱셈 — 개수 × 하나의 크기",
              parts=[["size", "원소 개수", "6"], ["itemsize", "원소 하나의 바이트", "4"], ["nbytes", "size × itemsize", "전체 메모리"]],
              calc="6 × 4 = {a.nbytes}바이트", comment="달걀 6개 × 한 개 무게 = 한 판 무게랑 같아요."),
    talk=[("asst", "smile", "정수인데 크기가 여러 가지예요? 32, 64…"),
          ("doc", "board", "담을 수 있는 범위가 달라요. 다음 카드에서 범위를 직접 재 봐요.")],
),
dict(
    id="dtype_limits", cmd="np.iinfo · np.finfo · 넘침", title="담을 수 있는 범위와 넘침",
    desc="정수 종류마다 담을 수 있는 가장 작은 수와 가장 큰 수가 정해져 있어요. int8은 −128부터 127까지입니다. "
         "범위를 넘으면 오류 없이 반대쪽 끝으로 돌아가 버리는데, 이를 넘침(overflow)이라고 해요. 소수에도 구별할 수 있는 가장 작은 차이(machine epsilon)가 있습니다.",
    code='''import numpy as np

print(np.iinfo(np.int8).min, np.iinfo(np.int8).max)
print(np.finfo(np.float64).eps)

x = np.array([127], dtype=np.int8)
print(x + 1)            # 넘침: 128이 아니다!
print(x.astype(np.int16) + 1)   # 더 큰 종류로 바꾸면 정상''',
    steps=[
        ("int8의 범위", "가장 작은 값 {np.iinfo(np.int8).min}, 가장 큰 값 {np.iinfo(np.int8).max}", ["np.iinfo(np.int8).min", "np.iinfo(np.int8).max"]),
        ("127 + 1", "128을 담을 수 없어서 반대쪽 끝 {(x + 1)[0]}이 됩니다. 오류 메시지도 없어요.", ["x + 1"]),
        ("더 큰 종류로", "int16으로 바꾼 뒤 더하면 {(x.astype(np.int16) + 1)[0]}이 맞게 나와요.", ["x.astype(np.int16) + 1"]),
    ],
    talk=[("asst", "shock", "127에 1을 더했는데 −128이요?!"),
          ("fly", "point", "오류도 안 나? 그게 제일 무섭지.")],
    ai=dict(title="AI 판단 코너 · 오류가 없다고 맞는 건 아니다",
            text="AI가 짜 준 코드가 오류 없이 돌아도, 작은 정수 종류에서 넘침이 났다면 숫자가 조용히 틀립니다. "
                 "결과가 갑자기 음수가 되거나 너무 작으면 dtype부터 확인하세요."),
),
dict(
    id="astype", cmd="a.astype(종류)", title="종류 바꾸기와 잘려 나가는 소수",
    desc="astype은 배열을 다른 종류로 바꾼 새 배열을 돌려줍니다. 소수를 정수로 바꾸면 반올림이 아니라 소수 부분을 그냥 버려요. "
         "−2.9는 −3이 아니라 −2가 됩니다(0 쪽으로 자르기).",
    code='''import numpy as np

a = np.array([1.9, -2.9])
print(a.astype(np.int32))     # 소수 부분 버림
print(np.round(a).astype(np.int32))   # 반올림이 필요하면 먼저 round''',
    steps=[
        ("원래 값", "소수 두 개예요.", ["a"]),
        ("astype(int32)", "1.9 → {a.astype(np.int32)[0]}, −2.9 → {a.astype(np.int32)[1]}. 버려진 소수만큼 값이 바뀌었어요.", ["a.astype(np.int32)"]),
        ("반올림 후 변환", "반올림을 원하면 round를 먼저 하고 바꿉니다: {np.round(a).astype(np.int32)}", ["np.round(a).astype(np.int32)"]),
    ],
    talk=[("asst", "sigh", "그냥 바꾸면 반올림해 줄 줄 알았어요…")],
),
dict(
    id="promotion", cmd="np.result_type · 섞어 계산", title="섞으면 넓은 쪽으로",
    desc="정수 배열과 소수 배열을 함께 계산하면 결과는 둘을 다 담을 수 있는 더 넓은 종류가 됩니다. 이것을 형 승격(type promotion)이라고 해요. "
         "정수끼리 나누기(/)도 결과는 소수입니다.",
    code='''import numpy as np

i = np.array([1, 2, 3])          # 정수
f = np.array([0.5, 0.5, 0.5])    # 소수
print(np.result_type(np.int32, np.float64))
print((i + f).dtype, i + f)
print((i / 2).dtype, i / 2)''',
    steps=[
        ("정수 + 소수", "결과 종류는 {(i + f).dtype}. 정수 1이 1.0처럼 다뤄졌어요.", ["i", "f", "i + f"]),
        ("정수 / 2", "나누기는 정수끼리여도 소수가 나옵니다: {i / 2}", ["i / 2"]),
    ],
    talk=[("asst", "proud", "2부 끝! 이름표 읽기는 이제 자신 있어요.")],
),
]
