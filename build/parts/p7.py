PART = dict(
    no=7, key="linalg", title="선형대수 맛보기", sub="내적 · 행렬곱 · 연립방정식 · 고윳값",
    learner="moa", mentor="x3",
    map="6부 요약하기 → <b>배열을 통째로 곱하는 행렬 계산</b> → 8부에서 실전 데이터를 다룹니다",
    situation="메뉴 3개의 판매량과 가격이 있을 때 '총매출 한 숫자'를 곱하기와 더하기 한 번에 구할 수 있을까요?",
    principle="내적은 같은 자리끼리 곱한 뒤 모두 더한 숫자 하나예요(판매량 · 가격 = 총매출). 행렬곱은 이 내적을 '왼쪽의 행 × 오른쪽의 열'마다 반복한 표입니다. "
              "그래서 안쪽 길이가 같아야 곱할 수 있어요. 인공지능의 신경망 계산 대부분이 이 행렬곱이에요.",
    work="총매출 계산, 추천 시스템의 유사도, 여러 조건을 동시에 만족하는 값 찾기(연립방정식), 데이터 압축(SVD)에 씁니다.",
    talk=[
        ("doc", "board", "이제 모아 씨 차례예요. X3 선배가 행렬을 보여 줄 거예요. 끝나면 제 시험이 기다립니다."),
        ("moa", "cheer", "박사님 시험이요? 차 한 잔 마시고 힘내서 해 볼게요!"),
        ("x3", "hint", "(…딸랑)"),
    ],
    wrap="행렬곱은 '왼쪽은 가로로, 오른쪽은 세로로 읽어 곱해서 더하기'예요. 답은 원래 식에 넣어 검산하면 확실합니다.",
    prompts=[
        dict(kind="만들기", text="메뉴 3개의 판매량 배열과 가격 배열의 내적으로 총매출을 구하고, 3개 지점의 판매량 표(3×3)와 가격 배열의 행렬곱으로 지점별 매출을 구하는 NumPy 코드를 짜 주세요. 행렬곱의 모양 규칙도 주석에 적어 주세요."),
        dict(kind="설명", text="A @ B와 A * B의 차이를 2×2 행렬 [[1, 2], [3, 4]]와 [[2, 0], [1, 2]]로 손계산하며 설명해 주세요. 결과의 각 숫자가 어디서 왔는지 적어 주세요."),
        dict(kind="검증", text="연립방정식 2x = 6, 4y = 8을 np.linalg.solve로 푼 결과가 [3., 2.]인지 확인하고, 이 답을 원래 식에 다시 넣어 검산하는 코드도 함께 주세요."),
    ],
    quiz=[
        dict(q="(2×3) 행렬과 (3×4) 행렬의 행렬곱(@) 결과 모양은?", o=["(2, 4)", "(3, 3)", "(2, 3)", "곱할 수 없다"], a=0,
             why="안쪽 3과 3이 같아서 곱할 수 있고, 바깥 2와 4가 결과 모양이 됩니다."),
        dict(q="Ax = b를 풀 때 권장하는 방법은?", o=["np.linalg.inv(A) @ b", "np.linalg.solve(A, b)", "A / b", "b / A"], a=1,
             why="solve가 역행렬을 따로 구하는 것보다 빠르고 오차에 강합니다."),
    ],
)

CARDS = [
dict(
    id="dot_norm", cmd="np.dot · np.linalg.norm", title="내적과 길이",
    desc="내적(np.dot)은 같은 자리끼리 곱해서 모두 더한 숫자 하나입니다. 판매량과 가격을 내적하면 총매출이 돼요. "
         "norm은 벡터의 길이(원점에서의 거리)로, 피타고라스 정리를 여러 방향으로 넓힌 계산입니다.",
    code='''import numpy as np

u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
print(np.dot(u, v))            # 1*4 + 2*5 + 3*6
print(u @ v)                   # 같은 계산
print(np.linalg.norm(u))       # 길이 √14

qty = np.array([3, 5, 2])            # 메뉴별 판매량
price = np.array([4500, 5000, 3000]) # 메뉴별 가격
print(qty @ price)                   # 총매출''',
    steps=[
        ("자리끼리 곱하기", "1×4, 2×5, 3×6 → {u * v}", ["u", "v", "u * v"]),
        ("모두 더하기", "4 + 10 + 18 = {np.dot(u, v)}", ["np.dot(u, v)"]),
        ("길이", "√(1² + 2² + 3²) = √14 ≈ {np.linalg.norm(u):.4f}", ["np.linalg.norm(u)"]),
        ("가게에 쓰면", "3×4500 + 5×5000 + 2×3000 = {qty @ price}원", ["qty @ price"]),
    ],
    math=dict(q="내적 기호 u · v는 어떻게 읽어요?", school="고등학교 수학 — 벡터의 내적, 중학교 — 피타고라스 정리",
              parts=[["u · v", "유 내적 브이", "같은 자리 곱의 합"], ["Σ uᵢvᵢ", "시그마", "i번째끼리 곱해 모두 더함"], ["‖u‖", "유의 노름", "길이 = √(u · u)"]],
              calc="1×4 + 2×5 + 3×6 = {np.dot(u, v)}, ‖u‖ = √(1+4+9) ≈ {np.linalg.norm(u):.3f}",
              comment="영수증에서 '수량 × 단가'를 줄마다 하고 맨 아래 합계 내는 거랑 똑같네요!"),
    talk=[("moa", "sparkle", "영수증 계산이 내적이었다니! 기록해 둘게요.")],
),
dict(
    id="cross_outer", cmd="np.cross · np.outer", title="외적과 바깥 곱 표",
    desc="cross(외적)는 3차원 벡터 두 개에 모두 수직인 새 벡터를 만듭니다. 물리·3D 그래픽에서 씁니다. "
         "outer는 첫 배열의 원소마다 둘째 배열 전체를 곱해 구구단 같은 표를 만들어요.",
    code='''import numpy as np

u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
w = np.cross(u, v)
print(w)
print(np.dot(w, u), np.dot(w, v))   # 수직이면 내적 0
print(np.outer([1, 2], [3, 4]))''',
    steps=[
        ("외적", "u × v = {w}", ["w"]),
        ("수직 확인", "w · u = {np.dot(w, u)}, w · v = {np.dot(w, v)} → 둘 다 0이라 수직이에요.", ["np.dot(w, u)", "np.dot(w, v)"]),
        ("outer", "1×3, 1×4 / 2×3, 2×4 → 구구단 표", ["np.outer([1, 2], [3, 4])"]),
    ],
    talk=[("moa", "think", "내적이 0이면 수직… 검산하는 방법까지 있어서 좋네요.")],
),
dict(
    id="matmul", cmd="A @ B · A * B · np.trace", title="행렬곱과 원소별 곱은 다르다",
    desc="A @ B(행렬곱)는 A의 행과 B의 열을 내적한 값으로 표를 채웁니다. A * B는 같은 자리끼리만 곱해요. 둘은 결과가 완전히 다릅니다. "
         "행렬곱은 A의 열 수와 B의 행 수가 같아야 해요. trace는 대각선 원소의 합입니다.",
    code='''import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print(A @ B)                         # 행렬곱
print(np.matmul(A, B))               # 같은 계산
print(np.einsum("ij,jk->ik", A, B))  # 같은 계산 (아인슈타인 표기)
print(A * B)                         # 자리끼리 곱
print(np.trace(A))                   # 대각선 합''',
    steps=[
        ("재료", "2×2 두 개예요.", ["A", "B"]),
        ("1행 · 1열", "(1×2) + (2×1) = {(A @ B)[0, 0]}", [("A", "np.array([[1,1],[0,0]], bool)"), ("B", "np.array([[1,0],[1,0]], bool)")]),
        ("행렬곱 결과", "네 자리 모두 행·열 내적: {(A @ B).tolist()}", ["A @ B"]),
        ("원소별 곱", "같은 자리끼리만: {(A * B).tolist()} — 완전히 달라요.", ["A * B"]),
        ("trace", "1 + 4 = {np.trace(A)}", [("A", "np.eye(2, dtype=bool)")]),
    ],
    math=dict(q="행렬곱 결과의 자리 하나는 어떻게 구해요?", school="고등학교 수학 — 행렬의 곱셈",
              parts=[["(AB)ᵢⱼ", "에이비의 i행 j열", "결과의 한 자리"], ["A의 i행", "가로 한 줄", "왼쪽에서"], ["B의 j열", "세로 한 줄", "오른쪽에서"], ["둘의 내적", "곱해서 더하기", "그 자리 값"]],
              calc="2행 1열: (3×2) + (4×1) = {(A @ B)[1, 0]}, 2행 2열: (3×0) + (4×2) = {(A @ B)[1, 1]}",
              comment="왼쪽은 가로로, 오른쪽은 세로로 읽는다. 손가락 두 개로 짚으니까 되네요!"),
    why=dict(problem="여러 조합의 '곱해서 더하기'를 한 번에 하고 싶다(지점별 매출, 신경망 계산).", limit="내적을 자리마다 반복문으로 돌리면 느리고 틀리기 쉽다.",
             solution="행렬곱 @ 하나로 모든 행×열 내적을 한꺼번에 계산한다.", easy="영수증 여러 장의 합계를 한 번에 내기."),
    talk=[("moa", "shock", "같은 '곱하기'인데 결과가 전혀 달라요!"),
          ("x3", "hint", "(…딸랑딸랑)")],
),
dict(
    id="linear_system", cmd="np.linalg.det · inv · solve", title="연립방정식 풀기",
    desc="Ax = b 모양의 연립방정식은 np.linalg.solve(A, b)로 풉니다. det(행렬식)이 0이 아니면 답이 하나로 정해져요. "
         "inv는 역행렬을 구하지만, 방정식을 풀 때는 solve가 더 빠르고 오차에 강합니다. 답은 꼭 원래 식에 넣어 검산해요.",
    code='''import numpy as np

A = np.array([[2., 0.], [0., 4.]])   # 2x + 0y = 6
b = np.array([6., 8.])               # 0x + 4y = 8
print(np.linalg.det(A))
print(np.linalg.inv(A))
x = np.linalg.solve(A, b)
print(x)
print(A @ x)                         # 검산: b와 같아야 함
print(np.linalg.matrix_rank(A), np.linalg.norm(b), np.linalg.cond(A))''',
    steps=[
        ("식", "2x = 6, 4y = 8 을 행렬 A와 b로 적었어요.", ["A", "b"]),
        ("행렬식", "2×4 − 0×0 = 8 ≠ 0 → 답이 하나예요. 실제 출력은 {repr(float(np.linalg.det(A)))}로, 소수 계산의 아주 작은 오차가 붙어요.", ["np.linalg.det(A)"]),
        ("풀기", "x = {x[0]}, y = {x[1]}", ["x"]),
        ("검산", "A @ x = {A @ x} → b와 같아요.", ["A @ x"]),
    ],
    why=dict(problem="여러 조건을 동시에 만족하는 값을 찾아야 한다.", limit="역행렬을 구해 곱하면 계산이 많고 작은 오차가 커질 수 있다.",
             solution="solve가 방정식을 직접 풀어 더 빠르고 안정적이다.", easy="자물쇠를 부수지 않고 열쇠로 여는 것."),
    talk=[("moa", "ok", "답을 다시 넣어 보는 것까지가 풀이예요. 기록 완료!")],
    ai=dict(title="AI 판단 코너 · 검산 한 줄의 힘",
            text="AI가 준 답이 맞는지 모를 때는 A @ x가 b와 같은지 np.allclose(A @ x, b)로 확인하세요. 원래 식에 넣어 보는 한 줄이 가장 확실한 검증입니다."),
),
dict(
    id="eig_svd", cmd="np.linalg.eig · eigh · svd · pinv", title="고윳값과 특이값 분해",
    desc="고유벡터는 행렬을 곱해도 방향이 바뀌지 않고 길이만 늘거나 주는 특별한 방향이고, 그 배율이 고윳값입니다. "
         "svd는 어떤 행렬이든 '돌리기 × 늘리기 × 돌리기'로 쪼개요. 대칭 행렬에는 eigh가 더 빠르고 결과를 작은 순서로 정리해 줍니다.",
    code='''import numpy as np

A = np.diag([3., 2.])              # x 방향 3배, y 방향 2배
vals, vecs = np.linalg.eig(A)
print(vals)
print(vecs)
print(np.linalg.eigh(A)[0])        # 작은 것부터
U, s, Vh = np.linalg.svd(A)
print(s)
print(U @ np.diag(s) @ Vh)         # 다시 조립하면 A
print(np.linalg.pinv(A))           # 유사역행렬''',
    steps=[
        ("행렬 A", "x 방향은 3배, y 방향은 2배로 늘리는 행렬이에요.", ["A"]),
        ("고윳값", "방향별 배율은 {vals.real}, 고유벡터는 x축과 y축이에요. NumPy {np.__version__}에서는 +0j(허수 부분 0)가 붙은 복소수로 나와요.", ["vals", "vecs.real"]),
        ("SVD 재조립", "특이값 {s}, U·Σ·Vh를 곱하면 원래 A로 돌아와요.", ["s", "U @ np.diag(s) @ Vh"]),
    ],
    talk=[("moa", "plant", "화분이 위로만 3배 자라는 것 같은 거네요. 방향은 그대로!")],
    tip="여기서는 대각 행렬로 단순하게 봤어요. 일반 행렬의 고윳값은 음수나 복소수도 나옵니다. 대칭 행렬이면 eigh를 쓰면 실수로 깔끔하게 나와요.",
    ai=dict(title="AI 판단 코너 · 버전마다 다른 출력",
            text="치트시트나 AI 답변에는 eig 결과가 [3., 2.]로 적혀 있지만, 이 페이지를 만든 NumPy {np.__version__}에서는 [3.+0.j 2.+0.j]로 나왔어요. 값은 같고 표기만 달라요. 출력이 예시와 다르면 버전부터 확인하세요(np.__version__)."),
),
]
