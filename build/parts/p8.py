PART = dict(
    no=8, key="practice", title="실전 정리", sub="난수 · 정렬과 집합 · 결측치 · 메모리 · 파일 · 문제 해결",
    learner="moa", mentor="x3",
    map="7부 선형대수 → <b>실제 데이터를 다루는 도구들</b> → 박사의 종합 시험과 실전 연습장",
    situation="센서 기록에 빈 값(nan)과 고장 값(inf)이 섞여 있다면, 평균을 그냥 구해도 될까요?",
    principle="실제 데이터는 비어 있고, 튀고, 섞여 있어요. 그래서 실전에서는 계산보다 '확인'이 먼저입니다. "
              "같은 결과를 다시 낼 수 있는지(난수 시드), 빈 값을 어떻게 다룰지, 원본을 지키는지(뷰와 복사), 저장하고 다시 불러올 수 있는지를 차례로 봅니다.",
    work="실험 재현(시드 고정), 센서·설문 데이터 정리, 큰 배열의 메모리 관리, 분석 결과 저장과 공유가 모두 여기 들어갑니다.",
    talk=[
        ("doc", "magic", "마지막 부예요. 이걸 마치면 제 종합 시험! 실제 데이터처럼 지저분한 문제를 냅니다."),
        ("moa", "tea", "그럼 차부터 준비할게요. X3 선배, 실전 도구를 보여 주세요!"),
        ("x3", "hint", "(…딸랑, 반짝)"),
    ],
    wrap="실제 데이터 앞에서는 계산보다 확인이 먼저예요. isfinite, 시드, copy, allclose가 확인 도구였어요.",
    prompts=[
        dict(kind="만들기", text="7일 동안의 센서 온도 배열에 nan과 inf가 섞여 있어요. 정상 값만 골라 평균·최고·최저를 구하고, 비정상 값이 있던 날짜 번호를 출력하는 NumPy 코드를 짜 주세요."),
        dict(kind="설명", text="np.random.default_rng(42)처럼 시드를 고정하면 왜 같은 난수가 나오는지, 그리고 시드를 고정해도 '호출 순서'가 바뀌면 결과가 달라지는 이유를 설명해 주세요."),
        dict(kind="검증", text="다음 주장이 맞는지 확인해 주세요. 'rng = np.random.default_rng(42) 다음 rng.permutation(5)는 [4, 0, 2, 1, 3]이다.' 직접 실행할 수 없다면 추측하지 말고 확인용 코드를 주세요."),
    ],
    quiz=[
        dict(q="np.nanmean([1, np.nan, np.inf])의 결과는?", o=["1.0", "nan", "inf", "오류"], a=2,
             why="nan 계열 함수는 nan만 무시하고 inf는 그대로 계산해 결과가 inf입니다."),
        dict(q="np.load로 남이 준 파일을 열 때 안전한 설정은?", o=["allow_pickle=True", "allow_pickle=False", "아무 설정이나", "mmap_mode='r+'"], a=1,
             why="pickle을 허용하면 파일 안의 코드가 실행될 수 있어요. 기본값 False를 유지합니다."),
    ],
    exam=dict(
        who="doc", title="박사의 종합 시험 · 지저분한 센서 데이터", pass_n=5,
        intro="일주일 온도 기록이에요: temp = np.array([21.5, np.nan, 23.0, 22.5, np.inf, 24.0, 22.0]). 1부부터 8부까지 배운 것을 모두 써 보세요. 계산기 대신 머리로, 막히면 앞 부로 돌아가도 좋아요.",
        qs=[
            dict(q="정상 값(nan도 inf도 아닌 값)은 몇 개일까요? → np.isfinite(temp).sum()",
                 code="import numpy as np\ntemp = np.array([21.5, np.nan, 23.0, 22.5, np.inf, 24.0, 22.0])\nn = np.isfinite(temp).sum()", ans="n",
                 wrong=["7", "6", "4"], pos=1, why="nan 1개와 inf 1개를 빼면 {n}개예요."),
            dict(q="np.nanmean(temp)의 결과는?",
                 code="import numpy as np\nimport warnings\nwarnings.simplefilter('ignore')\ntemp = np.array([21.5, np.nan, 23.0, 22.5, np.inf, 24.0, 22.0])\nm = np.nanmean(temp)", ans="m",
                 wrong=["22.6", "nan", "오류"], pos=0, why="nanmean은 nan만 건너뛰고 inf는 계산에 넣어요. 그래서 결과는 {m}입니다. 함정이에요!"),
            dict(q="정상 값만의 평균 temp[np.isfinite(temp)].mean()은?",
                 code="import numpy as np\ntemp = np.array([21.5, np.nan, 23.0, 22.5, np.inf, 24.0, 22.0])\nm = round(float(temp[np.isfinite(temp)].mean()), 2)", ans="m",
                 wrong=["22.5", "23.0", "inf"], pos=2, why="(21.5 + 23 + 22.5 + 24 + 22) ÷ 5 = {m}"),
            dict(q="정상 값 중 가장 더운 날의 번호는? → np.argmax(np.where(np.isfinite(temp), temp, -np.inf))",
                 code="import numpy as np\ntemp = np.array([21.5, np.nan, 23.0, 22.5, np.inf, 24.0, 22.0])\nd = np.argmax(np.where(np.isfinite(temp), temp, -np.inf))", ans="d",
                 wrong=["4", "6", "1"], pos=3, why="비정상 값을 −inf로 바꿔 두면 가장 큰 정상 값 24.0의 자리 {d}가 나와요. 그냥 argmax를 하면 inf가 있는 4번이 뽑혀요."),
            dict(q="메뉴 3개 × 7일 판매표 sales(3×7)와 가격 price(3,)로 '요일별 매출'을 구하려면 sales.T @ price. 결과 모양은?",
                 code="import numpy as np\nsales = np.ones((3, 7))\nprice = np.ones(3)\ns = (sales.T @ price).shape", ans="s",
                 wrong=["(3,)", "(7, 3)", "(3, 7)"], pos=0, why="(7×3) @ (3,) → 안쪽 3이 맞고 바깥 7이 남아 {s}"),
            dict(q="rng1 = np.random.default_rng(42), rng2 = np.random.default_rng(42)로 각각 random(3)을 뽑으면 둘이 같을까요?",
                 code="import numpy as np\nsame = bool(np.array_equal(np.random.default_rng(42).random(3), np.random.default_rng(42).random(3)))", ans="same",
                 wrong=["False"], pos=0, why="같은 시드, 같은 호출 순서면 결과가 같아요({same}). 그래서 실험을 다시 할 수 있습니다."),
        ],
        win="합격입니다! 지저분한 데이터 앞에서 먼저 확인하는 습관, 그게 이 페이지의 전부예요. 실전 연습장에서 직접 운영해 보세요.",
        lose="괜찮아요, 처음엔 다들 여기서 오래 봅니다. nan과 inf, 그리고 axis부터 다시 보고 오세요.",
    ),
)

CARDS = [
dict(
    id="rng_basic", cmd="np.random.default_rng(42)", title="다시 낼 수 있는 난수",
    desc="난수 생성기(rng)를 만들 때 시드(seed)라는 숫자를 주면, 같은 시드·같은 호출 순서에서 언제나 같은 난수가 나옵니다. "
         "실험을 다른 사람이 똑같이 다시 해 볼 수 있게 하는 장치예요. 아래 값은 모두 새 생성기(시드 42)에서 처음 뽑은 실제 결과입니다.",
    code='''import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(0, 10, size=3))      # 0~9 정수 3개

rng = np.random.default_rng(42)          # 처음부터 다시
print(rng.random(3))                    # 0~1 소수 3개

rng = np.random.default_rng(42)
print(rng.choice([10, 20, 30], 2, replace=False))  # 겹치지 않게 2개
rng = np.random.default_rng(42)
print(rng.permutation(5))               # 0~4 섞기''',
    steps=[
        ("정수", "0 이상 10 미만에서 3개 → {np.random.default_rng(42).integers(0, 10, size=3)}", ["np.random.default_rng(42).integers(0, 10, size=3)"]),
        ("소수", "0 이상 1 미만에서 3개", ["np.random.default_rng(42).random(3)"]),
        ("고르기 · 섞기", "choice는 {np.random.default_rng(42).choice([10, 20, 30], 2, replace=False)}, permutation은 {np.random.default_rng(42).permutation(5)}",
         ["np.random.default_rng(42).choice([10, 20, 30], 2, replace=False)", "np.random.default_rng(42).permutation(5)"]),
    ],
    why=dict(problem="난수를 쓰는 실험을 다른 사람도 똑같이 다시 해 봐야 한다.", limit="시드 없이 뽑으면 매번 결과가 달라 확인할 수 없다.",
             solution="시드를 정한 생성기(default_rng)를 쓰면 같은 순서로 같은 값이 나온다.", easy="같은 순서로 섞은 카드 한 벌을 나눠 주기."),
    talk=[("moa", "think", "치트시트에는 permutation(5)가 [4, 0, 2, 1, 3]이라고 적혀 있었는데…"),
          ("fly", "magnify", "직접 돌려 봐. 적힌 숫자 말고 나온 숫자를 믿어.")],
    ai=dict(title="AI 판단 코너 · 난수 예시는 꼭 실행해서",
            text="한 치트시트에 적힌 permutation(5)와 binomial(10, 0.5, 3) 결과는 실제로 돌려 보니 재현되지 않았어요(이 페이지의 값은 NumPy {np.__version__}에서 실행한 값). AI가 '시드 42면 이 값이 나온다'고 하면 반드시 실행해 확인하세요."),
),
dict(
    id="rng_dist", cmd="rng.normal · rng.uniform · rng.binomial", title="분포에서 뽑기",
    desc="normal은 평균 근처에 많이 모이는 종 모양(정규분포)에서, uniform은 범위 안에서 고르게, binomial은 '동전을 n번 던져 앞면이 몇 번?' 같은 횟수를 뽑습니다. "
         "많이 뽑을수록 평균이 이론값에 가까워져요.",
    code='''import numpy as np

rng = np.random.default_rng(42)
z = rng.normal(0, 1, 1000)          # 평균 0, 표준편차 1
print(round(z.mean(), 3), round(z.std(), 3))
u = rng.uniform(-1, 1, 5)           # -1~1 고르게 5개
print(u.round(2))
k = rng.binomial(10, 0.5, 3)        # 10번 던져 앞면 수, 3번
print(k)
x = np.array([1, 2, 3])
rng.shuffle(x)                      # 제자리 섞기 (None을 돌려줌)
print(x)''',
    steps=[
        ("정규분포 1000개", "평균 {z.mean():.3f}, 표준편차 {z.std():.3f} — 0과 1에 가까워요.", ["z[:6].round(3)"]),
        ("균등분포 · 이항분포", "−1과 1 사이에서 고르게 뽑은 값 5개, 그리고 동전 10번 중 앞면 수 {k}", ["u.round(2)", "k"]),
        ("shuffle", "shuffle은 새 배열을 주지 않고 x 자체를 섞어요 → {x}", ["x"]),
    ],
    talk=[("moa", "report", "uniform은 새 배열을 주고, shuffle은 원래 배열을 바꿔요. 다른 치트시트에선 이게 뒤섞여 있었대요.")],
),
dict(
    id="sort_search", cmd="np.sort · np.argsort · np.searchsorted", title="정렬과 자리 찾기",
    desc="np.sort는 정렬된 복사본을 돌려주고(원본은 그대로), a.sort()는 원본을 정렬합니다. argsort는 '정렬하려면 몇 번 원소를 어느 순서로 놓을지' 번호를 줘요. "
         "kind='stable'은 같은 값의 원래 순서를 지켜 줍니다. searchsorted는 정렬된 배열에 새 값을 끼울 자리를 찾아요.",
    code='''import numpy as np

a = np.array([3, 1, 3, 2])
print(np.sort(a), a)                    # 복사본, 원본 그대로
print(np.argsort(a, kind="stable"))     # 정렬 순서 번호
print(np.searchsorted([1, 3, 5], 4))    # 4를 넣을 자리''',
    steps=[
        ("정렬", "작은 순서로 {np.sort(a)}, 원본은 {a}", ["a", "np.sort(a)"]),
        ("argsort", "1(1번) → 2(3번) → 3(0번) → 3(2번) = {np.argsort(a, kind='stable')}. 같은 3끼리는 원래 순서를 지켰어요.", ["np.argsort(a, kind='stable')"]),
        ("searchsorted", "[1, 3, 5]에 4를 끼우면 {np.searchsorted([1, 3, 5], 4)}번 자리(5 앞)", ["np.array([1, 3, 5])", "np.searchsorted([1, 3, 5], 4)"]),
    ],
    talk=[("moa", "think", "np.sort는 원본을 안 바꾸는 거죠? 다른 자료엔 '제자리 정렬'이라고 돼 있었어요."),
          ("x3", "hint", "(…절레절레)")],
),
dict(
    id="sets", cmd="np.unique · union1d · intersect1d · isin", title="집합 계산",
    desc="unique는 중복을 빼고 정렬한 값, union1d는 합집합, intersect1d는 교집합, setdiff1d는 차집합을 줍니다. "
         "isin은 원소마다 '목록 안에 있는지'를 참/거짓으로 알려 줘서 마스크로 쓰기 좋아요.",
    code='''import numpy as np

a = np.array([3, 1, 3, 2])
print(np.unique(a))
print(np.union1d([1, 2], [2, 3]))
print(np.intersect1d([1, 2], [2, 3]))
print(np.setdiff1d([1, 2], [2, 3]))
print(np.isin(a, [2, 3]))''',
    steps=[
        ("unique", "중복을 뺀 {np.unique(a)}", ["a", "np.unique(a)"]),
        ("합 · 교 · 차", "A=[1, 2], B=[2, 3] → 합 {np.union1d([1, 2], [2, 3])}, 교 {np.intersect1d([1, 2], [2, 3])}, 차 {np.setdiff1d([1, 2], [2, 3])}",
         ["np.union1d([1, 2], [2, 3])", "np.intersect1d([1, 2], [2, 3])", "np.setdiff1d([1, 2], [2, 3])"]),
        ("isin", "2나 3인 자리만 참", [("a", "np.isin(a, [2, 3])")]),
    ],
    talk=[("moa", "ok", "단골손님 목록끼리 겹치는 사람 찾기에 딱이에요.")],
),
dict(
    id="nan_inf", cmd="np.isnan · np.isfinite · np.nanmean · np.nan_to_num", title="빈 값과 무한대 다루기",
    desc="nan은 '숫자가 아님(빈 값)', inf는 무한대입니다. 둘이 섞이면 평균·합계가 nan이나 inf로 망가져요. "
         "isnan·isinf·isfinite로 찾아내고, 정상 값만 골라 계산하거나 nan_to_num으로 정한 값으로 바꿉니다. nanmean 같은 nan 함수는 inf까지 무시하지는 않아요.",
    code='''import numpy as np

a = np.array([1., np.nan, 3., np.inf])
print(np.isnan(a), np.isinf(a))
print(np.isfinite(a))
print(a[np.isfinite(a)])                 # 정상 값만
print(np.nanmean([1, np.nan, 3]))        # nan만 빼고 평균
print(np.nan_to_num(a, nan=0, posinf=9)) # 바꿔 넣기''',
    steps=[
        ("찾기", "정상 값인 자리만 참: {np.isfinite(a)}", [("a", "~np.isfinite(a)"), "np.isfinite(a)"]),
        ("정상 값만", "{a[np.isfinite(a)]}", ["a[np.isfinite(a)]"]),
        ("nan 함수", "nan을 빼고 (1 + 3) ÷ 2 = {np.nanmean([1, np.nan, 3])}", ["np.nanmean([1, np.nan, 3])"]),
        ("바꿔 넣기", "nan → 0, inf → 9: {np.nan_to_num(a, nan=0, posinf=9)}", ["np.nan_to_num(a, nan=0, posinf=9)"]),
    ],
    why=dict(problem="실제 데이터에는 빈 값과 고장 값이 섞인다.", limit="그냥 평균을 내면 nan 하나 때문에 결과 전체가 nan이 된다.",
             solution="isfinite로 정상 값만 고르거나, nan 함수·nan_to_num으로 다룬다.", easy="썩은 사과 하나를 골라내고 나서 무게를 재기."),
    talk=[("moa", "shock", "nan 하나 때문에 평균 전체가 nan이 되다니!"),
          ("doc", "board", "그래서 실전에서는 계산 전에 isfinite부터 확인해요.")],
),
dict(
    id="memory", cmd="a.strides · np.shares_memory · a.copy()", title="메모리 속 배열: 뷰와 복사",
    desc="배열의 숫자는 메모리에 한 줄로 놓여 있고, strides는 '다음 행·다음 열로 가려면 몇 바이트 건너뛰나'를 적은 값입니다. "
         "a[:, ::2] 같은 슬라이스는 strides만 바꾼 뷰라서 메모리를 같이 써요. copy()는 완전히 새 메모리를 잡습니다.",
    code='''import numpy as np

a = np.arange(6, dtype=np.int32).reshape(2, 3)
print(a.strides)                     # (다음 행, 다음 열) 바이트
print(a.flags["C_CONTIGUOUS"])
b = a[:, ::2]                        # 한 열 건너 하나
print(b.strides, np.shares_memory(a, b))
c = a.copy()
print(np.shares_memory(a, c))
print(np.asfortranarray(a).strides)  # 열 우선으로 놓으면''',
    steps=[
        ("strides", "다음 행은 4바이트 × 3 = {a.strides[0]}, 다음 열은 {a.strides[1]}바이트", ["a", "a.strides"]),
        ("슬라이스 뷰", "열을 하나 건너뛰니 열 간격이 {b.strides[1]}바이트. 메모리 공유: {np.shares_memory(a, b)}", ["b", "b.strides"]),
        ("복사", "copy는 공유하지 않아요: {np.shares_memory(a, c)}", ["np.shares_memory(a, c)"]),
    ],
    talk=[("moa", "think", "같은 책장을 보는 창문이 뷰, 책을 한 권 더 사는 게 copy군요.")],
    tip="큰 배열을 다룰 때는 쓸데없는 copy를 줄이고, 원본을 지켜야 할 때만 copy하세요. 속도는 직접 재 보는 게 가장 정확해요.",
),
dict(
    id="save_load", cmd="np.save · np.load · np.savetxt · np.loadtxt", title="저장하고 다시 불러오기",
    desc="np.save는 배열을 .npy 파일로 저장해 종류와 모양을 그대로 지킵니다. 여러 배열은 savez로 묶어요. "
         "다른 프로그램과 주고받을 때는 savetxt로 CSV를 만들고 loadtxt로 읽습니다. 빈 값이 있는 글자 파일은 genfromtxt가 처리해 줘요.",
    code='''import numpy as np

a = np.array([[1., 10.], [2., 20.], [3., 30.]])
np.save("data.npy", a)
b = np.load("data.npy", allow_pickle=False)   # 안전 설정
print(b.shape)

np.savetxt("data.csv", a, delimiter=",")
c = np.loadtxt("data.csv", delimiter=",")
print(np.mean(c[:, 1]))                       # 둘째 열 평균

with open("gap.csv", "w") as f:
    f.write("1,10\\n2,\\n3,30\\n")               # 빈 값이 있는 파일
g = np.genfromtxt("gap.csv", delimiter=",")
print(g)''',
    steps=[
        ("npy 왕복", "저장 후 불러와도 모양 {b.shape} 그대로", ["b"]),
        ("CSV 왕복", "둘째 열 평균 (10 + 20 + 30) ÷ 3 = {np.mean(c[:, 1])}", [("c", "np.array([[False, True]]*3)")]),
        ("빈 값", "genfromtxt는 빈 자리를 nan으로 읽어요.", [("g", "np.isnan(g)")]),
    ],
    talk=[("moa", "report", "allow_pickle=False는 모르는 파일 속 코드가 실행되지 않게 막는 잠금장치래요.")],
),
dict(
    id="troubleshoot", cmd="오류 읽기 · np.allclose · all · any", title="자주 만나는 오류와 확인 도구",
    desc="입문 때 만나는 오류는 대부분 네 가지예요. 모양이 안 맞음(shape 확인), reshape 개수 불일치(원소 개수 확인), 번호가 범위를 넘음(축 길이 확인), 넘침(dtype 확인). "
         "확인 도구로는 all(모두 참?), any(하나라도 참?), allclose(소수가 거의 같은가?)가 있어요.",
    code='''import numpy as np

for name, f in [
    ("모양", lambda: np.ones((2, 3)) + np.ones(2)),
    ("reshape", lambda: np.arange(6).reshape(4, 2)),
    ("번호", lambda: np.arange(3)[5]),
]:
    try:
        f()
    except Exception as e:
        print(name, "→", type(e).__name__)

print(np.all([True, True]), np.any([False, True]))
print(0.1 + 0.2 == 0.3, np.allclose([0.1 + 0.2], [0.3]))''',
    steps=[
        ("세 가지 오류", "모양 → ValueError, reshape → ValueError, 번호 → IndexError. 오류 이름만 봐도 어디를 볼지 정해져요.", ["'모양 · reshape · 번호'"]),
        ("all · any", "모두 참? {np.all([True, True])} / 하나라도 참? {np.any([False, True])}", ["np.all([True, True])", "np.any([False, True])"]),
        ("소수 비교", "0.1 + 0.2 == 0.3은 {0.1 + 0.2 == 0.3}, allclose는 {np.allclose([0.1 + 0.2], [0.3])}", ["0.1 + 0.2"]),
    ],
    talk=[("moa", "cheer", "8부 끝! 오류가 무섭지 않아졌어요. 박사님, 시험 보러 갑니다!")],
),
]
