PART = dict(
    no=4, key="shape", title="모양 바꾸기", sub="reshape · 합치기 · 나누기 · 축 바꾸기",
    learner="sia", mentor="x2",
    map="3부 골라 꺼내기 → <b>배열의 모양 바꾸기</b> → 5부에서 모양이 다른 배열끼리 계산합니다",
    situation="한 줄로 받은 12개월 매출을 '분기 4개 × 3개월' 표로 보고 싶다면 숫자를 새로 적어야 할까요?",
    principle="배열의 숫자들은 메모리에 한 줄로 놓여 있고, 모양은 '몇 개씩 끊어 읽을지'를 정한 약속일 뿐이에요. "
              "그래서 원소 개수만 맞으면 숫자를 옮기지 않고도 모양을 바꿀 수 있습니다. 합치기와 나누기는 그 반대로 개수를 바꾸는 일이에요.",
    work="월별 데이터를 분기별 표로, 여러 지점 표를 하나로, 학습용·검증용으로 데이터를 나누는 일이 모두 여기 들어갑니다.",
    talk=[
        ("doc", "board", "4부부터는 시아 씨 차례예요. 담당은 X2 선배."),
        ("sia", "explain", "순서대로 정리하는 건 자신 있어요. 모양 바꾸기, 시작하겠습니다."),
        ("x2", "hint", "(…안경이 반짝)"),
    ],
    wrap="모양은 '몇 개씩 끊어 읽을지'의 약속이에요. 원소 개수만 맞으면 숫자를 옮기지 않고 모양을 바꿀 수 있어요.",
    prompts=[
        dict(kind="만들기", text="12개월 매출 배열을 4분기 × 3개월 표로 바꾸고, 분기별 합계를 구하는 NumPy 코드를 입문자용 주석과 함께 짜 주세요."),
        dict(kind="설명", text="np.concatenate와 np.stack의 차이를 '같은 서랍에 넣기'와 '새 서랍 만들기'로 비유해 설명하고, 두 함수의 결과 shape를 예로 보여 주세요."),
        dict(kind="검증", text="'np.dstack((np.array([1, 2]), np.array([3, 4])))의 결과는 shape가 (1, 2, 2)이고 array([[1, 3], [2, 4]])이다'라는 문장이 맞는지 확인해 주세요. 괄호 겹 수까지 정확히 봐 주세요."),
    ],
    quiz=[
        dict(q="원소 6개짜리 배열을 reshape(4, 2)로 바꾸면?", o=["4×2 표가 된다", "남는 자리는 0으로 채워진다", "오류가 난다", "앞의 6개만 들어간다"], a=2,
             why="4 × 2 = 8이라 원소 6개로는 만들 수 없어 오류가 납니다. 모양의 곱이 개수와 같아야 해요."),
        dict(q="concatenate와 stack 중 '차원이 하나 늘어나는' 쪽은?", o=["concatenate", "stack", "둘 다", "둘 다 아님"], a=1,
             why="stack은 새 축을 만들어 쌓고, concatenate는 있던 축에 이어 붙입니다."),
    ],
)

CARDS = [
dict(
    id="reshape", cmd="a.reshape(행, 열)", title="같은 숫자, 다른 모양",
    desc="reshape는 원소 순서는 그대로 두고 '몇 개씩 끊어 읽을지'만 바꿉니다. 새 모양의 곱이 원소 개수와 같아야 해요. "
         "한쪽에 −1을 쓰면 나머지에 맞춰 알아서 계산해 줍니다.",
    code='''import numpy as np

a = np.arange(6).reshape(2, 3)
print(a)
print(a.reshape(3, 2))
print(a.reshape(-1, 2))   # -1: 알아서 (여기선 3)''',
    steps=[
        ("2×3", "0~5를 3개씩 끊어 두 줄로 놓았어요.", ["a"]),
        ("3×2", "같은 순서를 2개씩 끊어 세 줄로 → 숫자 순서는 그대로예요.", ["a.reshape(3, 2)"]),
        ("−1 사용", "6 ÷ 2 = {6 // 2}, 그래서 행은 {a.reshape(-1, 2).shape[0]}개가 됩니다.", ["a.reshape(-1, 2).shape"]),
    ],
    why=dict(problem="한 줄 데이터를 표로 보거나, 표를 다른 모양으로 계산해야 한다.", limit="값을 새로 옮겨 적으면 실수가 생기고 느리다.",
             solution="reshape는 값은 그대로 두고 끊어 읽는 약속만 바꾼다.", easy="같은 구슬 목걸이를 몇 줄로 감느냐의 차이."),
    talk=[("sia", "explain", "순서는 그대로, 끊는 위치만 바꾼다. 정리 끝입니다.")],
),
dict(
    id="flatten_ravel", cmd="a.flatten() · a.ravel()", title="표를 다시 한 줄로",
    desc="flatten과 ravel은 여러 겹 배열을 한 줄로 펼칩니다. 결과 숫자는 같아요. 차이는 flatten은 언제나 새 복사본을 만들고, "
         "ravel은 가능하면 원본을 보는 뷰를 돌려준다는 점입니다.",
    code='''import numpy as np

a = np.arange(6).reshape(2, 3)
flat = a.flatten()   # 복사본
print(flat)
r = a.ravel()        # 뷰
r[0] = 100
print(a)          # ravel은 뷰라서 원본이 바뀜''',
    steps=[
        ("2×3 → 한 줄", "행 순서대로 이어 붙여 {flat}", ["flat"]),
        ("ravel은 뷰", "r[0]을 100으로 바꿨더니 a[0, 0]도 {a[0, 0]}으로 바뀌었어요. 복사본 flat은 그대로예요.", [("a", "[0]"), "flat"]),
    ],
    talk=[("sia", "think", "결과가 같아 보여도 하나는 복사, 하나는 창문이군요.")],
),
dict(
    id="expand_squeeze", cmd="np.expand_dims · np.squeeze", title="길이 1인 축 넣고 빼기",
    desc="길이가 1인 축은 값은 안 바꾸고 차원만 하나 늘립니다. expand_dims는 그런 축을 끼워 넣고, squeeze는 길이 1인 축을 모두 걷어 냅니다. "
         "모양이 (2,)와 (1, 2)처럼 미묘하게 달라 계산이 안 될 때 씁니다.",
    code='''import numpy as np

v = np.array([1, 2])
print(v.shape)
print(np.expand_dims(v, 0).shape)    # 앞에 축 추가
print(np.atleast_2d(v))              # 최소 2차원으로
z = np.zeros((1, 2, 1))
print(np.squeeze(z).shape)           # 길이 1 축 제거''',
    steps=[
        ("(2,) → (1, 2)", "값은 그대로, 괄호가 한 겹 늘었어요.", ["v", "np.expand_dims(v, 0)"]),
        ("(1, 2, 1) → (2,)", "길이 1인 축 두 개가 빠져 모양이 {np.squeeze(z).shape}가 됐어요.", ["z.shape", "np.squeeze(z).shape"]),
    ],
    talk=[("sia", "explain", "길이 1 축은 상자 포장지 같은 거네요. 씌우고, 벗기고.")],
),
dict(
    id="concat_stack", cmd="np.concatenate · np.stack", title="이어 붙이기와 쌓기",
    desc="concatenate(그리고 1차원에서의 hstack)는 있던 축 방향으로 이어 붙여 길이가 늘어납니다. "
         "stack(그리고 1차원에서의 vstack)은 새 축을 만들어 쌓아서 차원이 하나 늘어나요.",
    code='''import numpy as np

a = np.array([1, 2])
b = np.array([3, 4])
print(np.concatenate((a, b)))   # 같은 줄에 이어 붙임
print(np.stack((a, b)))         # 새 축으로 쌓음
print(np.vstack((a, b)))        # 1차원 두 개면 stack과 같은 결과''',
    steps=[
        ("재료", "길이 2짜리 두 개예요.", ["a", "b"]),
        ("concatenate", "한 줄로 이어 붙여 모양이 {np.concatenate((a, b)).shape}", ["np.concatenate((a, b))"]),
        ("stack", "새 축이 생겨 2×2 표, 모양 {np.stack((a, b)).shape}", ["np.stack((a, b))"]),
    ],
    talk=[("sia", "explain", "같은 서랍에 넣기가 concatenate, 새 서랍을 하나 더 만드는 게 stack이에요.")],
),
dict(
    id="column_dstack", cmd="np.column_stack · np.dstack", title="세로로 세우기와 깊이로 쌓기",
    desc="column_stack은 1차원 배열 각각을 세로 열로 세워 나란히 붙입니다. dstack은 세 번째 축(깊이) 방향으로 쌓아 3차원을 만들어요. "
         "사진의 빨강·초록·파랑 판을 겹칠 때 쓰는 방식입니다.",
    code='''import numpy as np

a = np.array([1, 2])
b = np.array([3, 4])
print(np.column_stack((a, b)))
d = np.dstack((a, b))
print(d.shape)
print(d)''',
    steps=[
        ("column_stack", "a가 왼쪽 열, b가 오른쪽 열이 됐어요.", ["np.column_stack((a, b))"]),
        ("dstack", "모양 {d.shape}의 3차원이에요. 괄호가 세 겹입니다.", ["d.shape", "d"]),
    ],
    talk=[("sia", "think", "어떤 치트시트에는 dstack 결과가 괄호 두 겹으로 적혀 있었대요."),
          ("x2", "hint", "(…절레절레)")],
    ai=dict(title="AI 판단 코너 · 모양과 그림이 맞나",
            text="모양이 (1, 2, 2)라고 적어 놓고 그림은 괄호 두 겹으로 그린 자료가 실제로 있었어요. 모양의 숫자 개수(3개)와 괄호 겹 수(3겹)가 같은지 세어 보면 바로 잡힙니다."),
),
dict(
    id="split", cmd="np.split · np.array_split", title="여러 조각으로 나누기",
    desc="split은 배열을 같은 크기 조각으로 나눕니다. 딱 나누어떨어지지 않으면 오류가 나요. array_split은 남는 것을 앞 조각부터 하나씩 더 줘서 "
         "고르지 않아도 나눠 줍니다. 2차원에서는 hsplit(세로로 자름)과 vsplit(가로로 자름)이 있어요.",
    code='''import numpy as np

a = np.arange(6)
print(np.split(a, 3))          # 똑같이 3조각
print(np.array_split(a, 4))    # 4조각 (고르지 않아도 됨)
b = a.reshape(2, 3)
print(np.vsplit(b, 2))         # 행 단위로 2조각''',
    steps=[
        ("split(a, 3)", "6 ÷ 3 = 2, 두 개씩 세 조각이에요.", ["np.split(a, 3)"]),
        ("array_split(a, 4)", "6을 4로 나누면 남는 2개를 앞 조각에 하나씩: 2·2·1·1", ["np.array_split(a, 4)"]),
        ("vsplit", "2×3 표를 위·아래 두 줄로 잘랐어요.", ["np.vsplit(b, 2)"]),
    ],
    talk=[("sia", "explain", "똑같이 나눌 때 split, 남아도 괜찮을 때 array_split.")],
),
dict(
    id="repeat_tile", cmd="np.repeat · np.tile", title="원소 반복과 덩어리 반복",
    desc="repeat는 원소 하나하나를 제자리에서 반복합니다(1, 1, 2, 2). tile은 배열 전체를 무늬처럼 통째로 반복해요(1, 2, 1, 2). "
         "리스트 곱하기와 닮은 건 tile 쪽입니다.",
    code='''import numpy as np

print(np.repeat([1, 2], 2))   # 원소마다 두 번
print(np.tile([1, 2], 2))     # 전체를 두 번''',
    steps=[
        ("repeat", "1을 두 번, 2를 두 번 → {np.repeat([1, 2], 2)}", ["np.repeat([1, 2], 2)"]),
        ("tile", "[1, 2] 덩어리를 두 번 → {np.tile([1, 2], 2)}", ["np.tile([1, 2], 2)"]),
    ],
    talk=[("sia", "smile", "repeat는 메아리, tile은 벽지 무늬예요.")],
),
dict(
    id="axis_transform", cmd="a.T · np.flip · np.rot90", title="뒤집고 돌리고 바꾸기",
    desc="a.T(전치)는 행과 열을 맞바꿔 (2, 3)을 (3, 2)로 만듭니다. np.flip(a, 1)은 좌우를 뒤집고, np.rot90(a)는 시계 반대 방향으로 90도 돌려요. "
         "전치와 회전은 모양이 바뀐다는 점을 기억하세요.",
    code='''import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(a.T)              # 행 ↔ 열
print(np.flip(a, 1))    # 좌우 뒤집기
print(np.rot90(a))      # 반시계 90도
print(np.moveaxis(np.zeros((2, 3, 4)), 0, -1).shape)''',
    steps=[
        ("원본 (2, 3)", "두 행 세 열이에요.", ["a"]),
        ("전치 a.T", "1행이 1열로 → 모양 {a.T.shape}", ["a.T"]),
        ("flip(a, 1)", "열 순서만 거꾸로, 모양은 그대로.", ["np.flip(a, 1)"]),
        ("rot90", "반시계로 돌리면 오른쪽 열이 맨 위로 → 모양 {np.rot90(a).shape}", ["np.rot90(a)"]),
    ],
    talk=[("sia", "proud", "4부 정리 완료. …조금 졸리지만 5부도 갑니다.")],
),
]
