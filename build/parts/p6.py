PART = dict(
    no=6, key="summary", title="요약하기", sub="합계와 축 · 통계 · 누적과 변화",
    learner="sia", mentor="x2",
    map="5부 한꺼번에 계산 → <b>많은 숫자를 몇 개로 요약</b> → 7부에서 행렬 계산으로 넘어갑니다",
    situation="메뉴 3개 × 30일 판매표가 있어요. 사장님이 원하는 건 '메뉴별 합계'일까요, '날짜별 합계'일까요?",
    principle="요약 함수는 여러 숫자를 하나로 줄입니다. 2차원 표에서는 '어느 방향으로 줄일지'를 axis로 정해요. "
              "axis=0은 위아래(행 방향)로 눌러 열마다 하나씩, axis=1은 좌우로 눌러 행마다 하나씩 남깁니다. '사라지는 축'을 고른다고 생각하면 덜 헷갈려요.",
    work="월 매출 합계, 평균 체류 시간, 점수의 표준편차, 누적 판매량, 전날 대비 증감이 모두 요약입니다.",
    talk=[
        ("doc", "think", "시아 씨, 이번 부가 끝나면 주판봇이 결과 맞히기 시험을 냅니다. 계산기는 쓰지 말고 머리로!"),
        ("sia", "doze", "(하품) …아, 네! 축만 안 헷갈리면 됩니다."),
        ("x2", "hint", "(…톡톡)"),
    ],
    wrap="axis는 '사라지는 축'이에요. 그리고 같은 이름의 함수라도 ddof 같은 기본값이 다를 수 있으니 적어 두는 게 안전해요.",
    prompts=[
        dict(kind="만들기", text="학생 5명 × 과목 3개 점수 배열에서 과목별 평균, 학생별 총점, 총점 1등 학생 번호를 구하는 NumPy 코드를 짜 주세요. axis를 왜 그렇게 골랐는지 주석으로 설명해 주세요."),
        dict(kind="설명", text="np.var(a)와 np.var(a, ddof=1)의 차이를 '모집단'과 '표본'이라는 말로, 숫자 [1, 2, 3, 4, 5]를 예로 들어 손계산 과정과 함께 설명해 주세요."),
        dict(kind="검증", text="np.std([1, 2, 3, 4, 5])의 값이 1.414인지 1.581인지 확인해 주세요. 두 값이 각각 어떤 계산에서 나오는지, 그리고 직접 실행했는지 추측했는지 밝혀 주세요."),
    ],
    quiz=[
        dict(q="2×3 표에서 np.sum(a, axis=0)의 결과 길이는?", o=["2", "3", "6", "1"], a=1,
             why="axis=0(행 방향)이 사라지므로 열 3개마다 하나씩 남아요."),
    ],
    exam=dict(
        who="robo", title="주판봇의 시험 · 결과 맞히기", pass_n=5,
        intro="삐빅! 코드만 보고 결과를 맞혀 봐. 실행 버튼은 금지. 내 예상은 늘 크고 화려하지만… 정답은 하나야.",
        qs=[
            dict(q="a = np.array([[1, 2, 3], [4, 5, 6]]) 일 때 np.sum(a, axis=0)은?",
                 code="import numpy as np\na = np.array([[1, 2, 3], [4, 5, 6]])", ans="np.sum(a, axis=0)",
                 wrong=["[6, 15]", "21", "[1, 2, 3]"], pos=0, why="위아래로 더해 열마다 1+4, 2+5, 3+6 = {np.sum(a, axis=0)}"),
            dict(q="같은 a에서 np.argmax(a)는?",
                 code="import numpy as np\na = np.array([[1, 2, 3], [4, 5, 6]])", ans="np.argmax(a)",
                 wrong=["6", "(1, 2)", "1"], pos=2, why="가장 큰 6은 한 줄로 펼쳤을 때 {np.argmax(a)}번 자리예요."),
            dict(q="np.var([1, 2, 3, 4, 5]) 는? (기본 설정)",
                 code="import numpy as np\nv = np.var([1, 2, 3, 4, 5])", ans="v",
                 wrong=["2.5", "1.414", "3.0"], pos=1, why="편차 제곱 4+1+0+1+4 = 10을 개수 5로 나눠 {v}. 2.5는 ddof=1일 때예요."),
            dict(q="np.cumsum([1, 2, 3]) 은?",
                 code="import numpy as np\nc = np.cumsum([1, 2, 3])", ans="c",
                 wrong=["6", "[1, 2, 6]", "[1, 2, 3]"], pos=3, why="1, 1+2, 1+2+3 → {c}"),
            dict(q="np.diff([1, 4, 9]) 의 결과 길이는?",
                 code="import numpy as np\nd = len(np.diff([1, 4, 9]))", ans="d",
                 wrong=["3", "1", "4"], pos=0, why="이웃끼리 뺀 차이라 원래보다 하나 짧은 {d}개예요."),
            dict(q="np.sum(a, axis=1, keepdims=True).shape 는? (a는 2×3)",
                 code="import numpy as np\na = np.ones((2, 3))\ns = np.sum(a, axis=1, keepdims=True).shape", ans="s",
                 wrong=["(2,)", "(1, 3)", "(3, 1)"], pos=1, why="행마다 하나씩 남고 축은 길이 1로 유지돼 {s}"),
        ],
        win="삐빅… 다섯 개 이상 맞혔어? 이번 판은 내가 손절. 축 읽는 눈, 인정이야.",
        lose="삐빅! 아직은 내 쪽에 투자할 때가 아니야. 축이 사라지는 방향부터 다시!",
    ),
)

CARDS = [
dict(
    id="sum_axis", cmd="np.sum(a, axis=…) · keepdims", title="합계와 축 고르기",
    desc="np.sum(a)는 전부 더해 숫자 하나를 줍니다. axis=0이면 위아래로 더해 열마다 하나, axis=1이면 좌우로 더해 행마다 하나가 남아요. "
         "keepdims=True를 주면 사라진 축을 길이 1로 남겨 두어, 원래 표와 다시 계산(브로드캐스팅)하기 쉽습니다.",
    code='''import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(np.sum(a))              # 전부
print(np.sum(a, axis=0))      # 열마다 (위아래로)
print(np.sum(a, axis=1))      # 행마다 (좌우로)
k = np.sum(a, axis=1, keepdims=True)
print(k.shape)
print(a / k)                  # 행 합계로 나눠 비율 만들기''',
    steps=[
        ("전부", "1+2+3+4+5+6 = {np.sum(a)}", ["a", "np.sum(a)"]),
        ("axis=0", "위아래로 눌러 열마다 → {np.sum(a, axis=0)}", ["np.sum(a, axis=0)"]),
        ("axis=1", "좌우로 눌러 행마다 → {np.sum(a, axis=1)}", ["np.sum(a, axis=1)"]),
        ("keepdims", "모양 {k.shape}로 남겨 두면 a / k로 행마다 비율을 바로 구해요.", ["k", "a / k"]),
    ],
    talk=[("sia", "think", "axis=0이 '행'인데 결과는 열마다 나와서 헷갈려요."),
          ("doc", "board", "axis는 '사라지는 축'이에요. 0번 축(행 방향)이 눌려 없어진다고 읽어요.")],
),
dict(
    id="min_max_arg", cmd="np.min · np.argmax · np.ptp · np.prod", title="가장 큰 값, 그리고 그 자리",
    desc="min과 max는 값을, argmin과 argmax는 그 값이 있는 자리 번호를 줍니다. 2차원에서 axis 없이 쓰면 한 줄로 펼친 번호예요. "
         "ptp는 최댓값 − 최솟값(범위), prod는 모두 곱한 값입니다.",
    code='''import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(np.min(a), np.max(a))
print(np.argmin(a), np.argmax(a))   # 펼친 번호
r, c = np.unravel_index(np.argmax(a), a.shape)
print(r, c)                         # (행, 열)로
print(np.ptp(a), np.prod(a))''',
    steps=[
        ("값", "최솟값 {np.min(a)}, 최댓값 {np.max(a)}", [("a", "(a == a.min()) | (a == a.max())")]),
        ("자리", "펼친 번호로 {np.argmin(a)}과 {np.argmax(a)}. (행, 열)로는 {np.unravel_index(np.argmax(a), a.shape)}", ["a.reshape(-1)", "np.argmax(a)"]),
        ("범위 · 곱", "6 − 1 = {np.ptp(a)}, 1×2×3×4×5×6 = {np.prod(a)}", ["np.ptp(a)", "np.prod(a)"]),
    ],
    talk=[("robo", "chart", "삐빅, 제일 큰 값 6! 그게 제일 중요해!"),
          ("sia", "explain", "업무에선 '어느 날이' 제일 컸는지, 즉 argmax가 더 쓸모 있을 때가 많아요.")],
),
dict(
    id="mean_std", cmd="np.mean · np.median · np.std · np.average", title="평균, 가운데, 흩어진 정도",
    desc="mean은 평균, median은 크기순으로 세웠을 때 가운데 값입니다. std(표준편차)는 값들이 평균에서 평균적으로 얼마나 떨어져 있는지를 나타내요. "
         "average는 weights를 주면 가중 평균을 계산합니다.",
    code='''import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(np.mean(a), np.median(a))
print(np.std(a))
print(np.average(a, weights=[1, 1, 1, 1, 6]))  # 마지막 값에 무게''',
    steps=[
        ("평균 · 가운데", "평균 {np.mean(a)}, 가운데 값 {np.median(a)}", ["a"]),
        ("편차", "평균 3에서 각 값까지 거리: {a - a.mean()}", ["a - a.mean()"]),
        ("표준편차", "거리의 제곱 평균 {np.mean((a - a.mean()) ** 2)}의 제곱근 → {np.std(a):.3f}", ["(a - a.mean()) ** 2", "np.std(a)"]),
        ("가중 평균", "5에 무게 6을 주면 평균이 {np.average(a, weights=[1, 1, 1, 1, 6])}까지 끌려가요.", ["np.average(a, weights=[1, 1, 1, 1, 6])"]),
    ],
    math=dict(q="표준편차 식이 무서워요. 기호 하나씩 알려 주세요.", school="중학교 통계 — 분산과 표준편차",
              parts=[["xᵢ", "엑스 아이", "i번째 값"], ["μ (뮤)", "평균", "모든 값의 평균"], ["(xᵢ − μ)²", "편차의 제곱", "음수가 사라지게 제곱"], ["σ = √(평균 제곱편차)", "시그마", "표준편차"]],
              calc="(4 + 1 + 0 + 1 + 4) ÷ 5 = {np.var(a)} → √{np.var(a)} ≈ {np.std(a):.3f}",
              comment="평균에서 떨어진 거리를 제곱해 평균 내고, 다시 제곱근. 단위가 원래대로 돌아오는 거네요."),
    talk=[("sia", "explain", "평균이 같아도 std가 크면 들쭉날쭉한 데이터예요.")],
),
dict(
    id="var_percentile", cmd="np.var(ddof=…) · np.percentile", title="분산의 두 가지와 백분위수",
    desc="np.var는 기본으로 개수 N으로 나눕니다(모집단 분산). 표본으로 모집단을 짐작할 때는 ddof=1을 줘서 N − 1로 나눠요(표본 분산). "
         "percentile(a, 25)는 아래에서 25% 지점의 값(1사분위수), quantile은 같은 일을 0~1 비율로 받습니다.",
    code='''import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(np.var(a))            # N으로 나눔
print(np.var(a, ddof=1))    # N-1로 나눔
print(np.percentile(a, 25), np.quantile(a, 0.75))''',
    steps=[
        ("ddof=0 (기본)", "제곱편차 합 10 ÷ 5 = {np.var(a)}", ["np.var(a)"]),
        ("ddof=1", "10 ÷ 4 = {np.var(a, ddof=1)}", ["np.var(a, ddof=1)"]),
        ("사분위수", "25% 지점 {np.percentile(a, 25)}, 75% 지점 {np.quantile(a, 0.75)}", [("a", "[1, 3]")]),
    ],
    talk=[("robo", "calc", "삐빅, 2.5가 더 크니까 2.5가 정답이지!"),
          ("fly", "magnify", "어느 쪽이 맞는지는 '전체'냐 '일부'냐에 달렸어. 크기로 고르는 게 아니야.")],
    ai=dict(title="AI 판단 코너 · 같은 이름, 다른 기본값",
            text="NumPy의 std·var는 기본이 N으로 나누고, pandas의 std·var는 기본이 N − 1로 나눕니다. AI가 둘을 섞어 쓴 코드는 숫자가 조금씩 어긋나요. ddof를 직접 적어 두는 습관이 안전합니다."),
),
dict(
    id="cumsum_diff", cmd="np.cumsum · np.cumprod · np.diff", title="쌓아 가기와 차이 보기",
    desc="cumsum은 앞에서부터 차례로 더한 누적합, cumprod는 누적곱입니다. diff는 이웃한 두 값의 차이를 구해 원래보다 하나 짧아요. "
         "누적과 차이는 서로 되돌리는 관계예요.",
    code='''import numpy as np

daily = np.array([1, 2, 3])
print(np.cumsum(daily))      # 누적 판매량
print(np.cumprod(daily))
total = np.array([1, 4, 9])
print(np.diff(total))        # 전날 대비 증가''',
    steps=[
        ("누적합", "1 → 1+2 → 1+2+3 = {np.cumsum(daily)}", ["daily", "np.cumsum(daily)"]),
        ("누적곱", "1 → 1×2 → 1×2×3 = {np.cumprod(daily)}", ["np.cumprod(daily)"]),
        ("차이", "4−1, 9−4 → {np.diff(total)} (길이 {len(np.diff(total))})", ["total", "np.diff(total)"]),
    ],
    talk=[("sia", "explain", "누적은 '지금까지 합계', diff는 '어제보다 얼마나'예요.")],
),
dict(
    id="gradient_trapezoid", cmd="np.gradient · np.trapezoid", title="기울기 어림과 넓이 어림",
    desc="gradient는 점마다 기울기(변화 속도)를 어림합니다. 안쪽 점은 양옆 두 점으로, 양 끝은 한쪽 이웃으로 계산해요. "
         "trapezoid는 점들을 직선으로 잇고, 그 아래를 '두 변이 평행한 사각형' 조각으로 나눠 넓이를 더합니다(적분 어림). 함수 이름 trapezoid가 이 도형의 영어 이름이에요. NumPy 2부터 옛 이름 trapz 대신 trapezoid를 씁니다.",
    code='''import numpy as np

y = np.array([0., 1., 4.])     # x = 0, 1, 2에서의 값
print(np.gradient(y))          # 점마다 기울기
print(np.trapezoid([0, 1, 2], x=[0, 1, 2]))  # 넓이''',
    steps=[
        ("기울기", "끝 (1−0)/1, 가운데 (4−0)/2, 끝 (4−1)/1 → {np.gradient(y)}", ["y", "np.gradient(y)"]),
        ("넓이", "첫 조각 0.5 + 둘째 조각 1.5 = {np.trapezoid([0, 1, 2], x=[0, 1, 2])}", ["np.trapezoid([0, 1, 2], x=[0, 1, 2])"]),
    ],
    math=dict(q="가운데 점은 왜 2로 나눠요?", school="고등학교 수학 — 평균변화율과 미분",
              parts=[["Δy ÷ Δx", "델타 와이 나누기 델타 엑스", "평균변화율"], ["양옆 점 사용", "(4 − 0) ÷ (2 − 0)", "가운데 기울기"], ["평행한 두 변 사각형", "(윗변 + 아랫변) × 높이 ÷ 2", "넓이 한 조각"]],
              calc="(0+1)×1÷2 + (1+2)×1÷2 = 0.5 + 1.5 = {np.trapezoid([0, 1, 2], x=[0, 1, 2])}",
              comment="양옆 점까지 거리가 2라서 2로 나누는 거군요. 미분을 숫자로 흉내 내는 셈이네요."),
    talk=[("sia", "proud", "6부 정리 끝. 주판봇 씨, 시험지 주세요. (하품은 참았어요.)")],
),
]
