# 보면서 배우는 NumPy — 모든 예제 코드 (NumPy 2.5.3에서 실행 확인)

# ======== ── 1부 · 리스트와 배열은 곱하기가 다르다 (np.array(list) * 2)
import numpy as np

sales = [1, 2]                 # 파이썬 리스트
print(sales * 2)               # 리스트 곱하기: 이어 붙이기

arr = np.array([1, 2])         # NumPy 배열
print(arr * 2)                 # 배열 곱하기: 원소마다 2배

# ======== ── 1부 · 한 줄 배열과 표 모양 배열 (np.array([[…], […]]))
import numpy as np

week = np.array([12, 15, 9, 20])        # 1차원: 4일 판매량
print(week)

table = np.array([[12, 15, 9],          # 2차원: 2개 메뉴 × 3일
                  [ 7,  8, 11]])
print(table)

# ======== ── 1부 · 모양만 정하고 채워 만들기 (np.zeros · np.ones · np.full)
import numpy as np

z = np.zeros((2, 3))        # 0으로 채운 2×3
o = np.ones((2, 3))         # 1로 채운 2×3
f = np.full((2, 3), 7)      # 7로 채운 2×3
print(z)
print(o)
print(f)

# ======== ── 1부 · 본뜨기와 빈 그릇 (np.zeros_like · np.empty)
import numpy as np

a = np.array([[2, 4], [6, 8]])
print(np.zeros_like(a))      # a와 같은 모양·종류, 0으로
print(np.full_like(a, 9))    # a와 같은 모양·종류, 9로

box = np.empty((2, 2))       # 자리만 잡음 (값은 아무거나)
box[:] = 5                   # 그래서 바로 덮어쓴다
print(box)

# ======== ── 1부 · 간격을 정해 숫자 줄 세우기 (np.arange(시작, 끝, 간격))
import numpy as np

print(np.arange(0, 6, 2))   # 0에서 시작, 2씩, 6 전까지
print(np.arange(5))         # 0부터 5 전까지 (간격 1)

# ======== ── 1부 · 개수를 정해 고르게 나누기 (np.linspace · np.logspace)
import numpy as np

print(np.linspace(0, 1, 5))    # 0~1을 5개로
print(np.logspace(0, 2, 3))    # 10**0 ~ 10**2 를 3개로

# ======== ── 1부 · 대각선만 1인 단위행렬 (np.eye · np.identity)
import numpy as np

print(np.eye(3))          # 3×3 단위행렬
print(np.eye(2, 3))       # 2×3 (정사각이 아니어도 됨)
print(np.identity(2))     # 정사각만 만드는 버전

# ======== ── 2부 · 모양 · 차원 · 개수 (a.shape · a.ndim · a.size)
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(a.shape)   # (행, 열)
print(a.ndim)    # 축의 수
print(a.size)    # 원소 개수

# ======== ── 2부 · 숫자의 종류와 메모리 (a.dtype · a.itemsize · a.nbytes)
import numpy as np

a = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)
print(a.dtype)      # 원소의 종류
print(a.itemsize)   # 원소 하나의 바이트
print(a.nbytes)     # 전체 바이트

b = a.astype(np.int64)
print(b.itemsize, b.nbytes)

# ======== ── 2부 · 담을 수 있는 범위와 넘침 (np.iinfo · np.finfo · 넘침)
import numpy as np

print(np.iinfo(np.int8).min, np.iinfo(np.int8).max)
print(np.finfo(np.float64).eps)

x = np.array([127], dtype=np.int8)
print(x + 1)            # 넘침: 128이 아니다!
print(x.astype(np.int16) + 1)   # 더 큰 종류로 바꾸면 정상

# ======== ── 2부 · 종류 바꾸기와 잘려 나가는 소수 (a.astype(종류))
import numpy as np

a = np.array([1.9, -2.9])
print(a.astype(np.int32))     # 소수 부분 버림
print(np.round(a).astype(np.int32))   # 반올림이 필요하면 먼저 round

# ======== ── 2부 · 섞으면 넓은 쪽으로 (np.result_type · 섞어 계산)
import numpy as np

i = np.array([1, 2, 3])          # 정수
f = np.array([0.5, 0.5, 0.5])    # 소수
print(np.result_type(np.int32, np.float64))
print((i + f).dtype, i + f)
print((i / 2).dtype, i / 2)

# ======== ── 3부 · 번호로 하나 집기 (a[0] · a[-1])
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[0])     # 첫 원소
print(a[-1])    # 마지막 원소
a[1] = 99       # 두 번째 원소 바꾸기
print(a)

# ======== ── 3부 · 범위로 잘라 꺼내기 (a[시작:끝:간격])
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[1:4])    # 1번부터 4번 전까지
print(a[::2])    # 하나 건너 하나
print(a[::-1])   # 거꾸로

# ======== ── 3부 · 자른 조각은 원본과 이어져 있다 (b = a[1:4] (뷰))
import numpy as np

a = np.array([10, 20, 30, 40, 50])
b = a[1:4]          # 뷰: 같은 메모리를 본다
b[0] = 99
print(a)            # 원본도 바뀜!

c = a[1:4].copy()   # 복사본: 따로 떨어진다
c[0] = -1
print(a)            # 원본 그대로

# ======== ── 3부 · 표에서 행과 열로 집기 (a[행, 열])
import numpy as np

a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a[1, 2])     # 1행 2열
print(a[:, 1])     # 1번 열 전체
print(a[0, :])     # 0번 행 전체
print(a[:, 1:])    # 1번 열부터 끝까지

# ======== ── 3부 · 3차원은 면 · 행 · 열 (b[면, 행, 열] · b[..., 0])
import numpy as np

b = np.arange(8).reshape(2, 2, 2)
print(b)
print(b[1, 0, 1])    # 1번 면, 0행, 1열
print(b[..., 0])     # 모든 면·행의 0번 열

# ======== ── 3부 · 조건으로 거르기 (마스크) (a[a > 20] · np.where)
import numpy as np

a = np.array([10, 20, 30, 40])
mask = a > 20
print(mask)
print(a[mask])                    # 참인 것만
print(np.where(a > 20, a, 0))     # 거짓 자리는 0으로
print(np.count_nonzero(mask))     # 참의 개수
print(np.nonzero(mask)[0])        # 참인 자리 번호

# ======== ── 3부 · 번호 목록으로 꺼내기 (팬시 인덱싱) (a[[3, 0, 3]] · np.take)
import numpy as np

a = np.array([10, 20, 30, 40])
print(a[[3, 0, 3]])       # 3번, 0번, 3번
print(np.take(a, [1, 3])) # 같은 일을 함수로

f = a[[0, 1]]             # 복사본
f[0] = -1
print(a)                  # 원본 그대로

# ======== ── 4부 · 같은 숫자, 다른 모양 (a.reshape(행, 열))
import numpy as np

a = np.arange(6).reshape(2, 3)
print(a)
print(a.reshape(3, 2))
print(a.reshape(-1, 2))   # -1: 알아서 (여기선 3)

# ======== ── 4부 · 표를 다시 한 줄로 (a.flatten() · a.ravel())
import numpy as np

a = np.arange(6).reshape(2, 3)
flat = a.flatten()   # 복사본
print(flat)
r = a.ravel()        # 뷰
r[0] = 100
print(a)          # ravel은 뷰라서 원본이 바뀜

# ======== ── 4부 · 길이 1인 축 넣고 빼기 (np.expand_dims · np.squeeze)
import numpy as np

v = np.array([1, 2])
print(v.shape)
print(np.expand_dims(v, 0).shape)    # 앞에 축 추가
print(np.atleast_2d(v))              # 최소 2차원으로
z = np.zeros((1, 2, 1))
print(np.squeeze(z).shape)           # 길이 1 축 제거

# ======== ── 4부 · 이어 붙이기와 쌓기 (np.concatenate · np.stack)
import numpy as np

a = np.array([1, 2])
b = np.array([3, 4])
print(np.concatenate((a, b)))   # 같은 줄에 이어 붙임
print(np.stack((a, b)))         # 새 축으로 쌓음
print(np.vstack((a, b)))        # 1차원 두 개면 stack과 같은 결과

# ======== ── 4부 · 세로로 세우기와 깊이로 쌓기 (np.column_stack · np.dstack)
import numpy as np

a = np.array([1, 2])
b = np.array([3, 4])
print(np.column_stack((a, b)))
d = np.dstack((a, b))
print(d.shape)
print(d)

# ======== ── 4부 · 여러 조각으로 나누기 (np.split · np.array_split)
import numpy as np

a = np.arange(6)
print(np.split(a, 3))          # 똑같이 3조각
print(np.array_split(a, 4))    # 4조각 (고르지 않아도 됨)
b = a.reshape(2, 3)
print(np.vsplit(b, 2))         # 행 단위로 2조각

# ======== ── 4부 · 원소 반복과 덩어리 반복 (np.repeat · np.tile)
import numpy as np

print(np.repeat([1, 2], 2))   # 원소마다 두 번
print(np.tile([1, 2], 2))     # 전체를 두 번

# ======== ── 4부 · 뒤집고 돌리고 바꾸기 (a.T · np.flip · np.rot90)
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(a.T)              # 행 ↔ 열
print(np.flip(a, 1))    # 좌우 뒤집기
print(np.rot90(a))      # 반시계 90도
print(np.moveaxis(np.zeros((2, 3, 4)), 0, -1).shape)

# ======== ── 5부 · 같은 자리끼리 계산 (벡터 연산) (a + b · np.add · out=)
import numpy as np

a = np.array([2, 4])
b = np.array([1, 2])
print(a + b, a - b, a * b, a / b)
print(a // b, a % b)          # 몫, 나머지
print(np.equal(a, b))         # 자리마다 같은지

out = np.empty_like(a)
np.add(a, b, out=out)         # 결과를 미리 만든 그릇에
print(out)

# ======== ── 5부 · 브로드캐스팅: 모양이 달라도 계산 ((2, 1) + (3,) → (2, 3))
import numpy as np

col = np.array([[1], [2]])        # 모양 (2, 1)
row = np.array([10, 20, 30])      # 모양 (3,)
print(col + row)
print(np.broadcast_shapes((2, 1), (3,)))

sales = np.array([[3, 5, 2],      # 2일 × 메뉴 3개 판매량
                  [4, 1, 6]])
price = np.array([4500, 5000, 3000])  # 메뉴별 가격 (3,)
print(sales * price)              # 날짜·메뉴별 매출

# ======== ── 5부 · 브로드캐스팅이 안 될 때 ((2, 3) + (2,) → 오류)
import numpy as np

a = np.ones((2, 3))
b = np.array([10, 20])           # 모양 (2,)
try:
    print(a + b)
except ValueError as e:
    print("오류:", e)

print(a + b[:, None])            # (2,) → (2, 1)로 세워서 해결

# ======== ── 5부 · 수학 함수도 원소마다 (np.abs · np.sqrt · np.exp · np.log)
import numpy as np

print(np.abs([-2, 3]))
print(np.sqrt([4, 9]))          # 결과는 소수
print(np.power([2, 3], 2))
print(np.sign([-4, 0, 5]))
print(np.exp(0), np.log(1), np.log10(100), np.log2(8))

# ======== ── 5부 · 반올림과 자르기 (np.round · floor · ceil · trunc · clip)
import numpy as np

print(np.round([0.5, 1.5, 2.5]))     # 짝수 쪽으로
print(np.floor(-1.2), np.ceil(-1.2), np.trunc(-1.2))
print(np.clip([-2, 3, 9], 0, 5))     # 0~5 밖은 경계로

# ======== ── 5부 · 삼각함수는 라디안으로 (np.sin · np.cos · np.deg2rad)
import numpy as np

print(np.sin(np.pi / 2), np.cos(0))
print(np.deg2rad(180), np.rad2deg(np.pi))
print(np.sin(np.deg2rad(30)))      # 30도의 사인
print(np.cos(np.pi / 2))           # 0에 아주 가까운 수

# ======== ── 6부 · 합계와 축 고르기 (np.sum(a, axis=…) · keepdims)
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(np.sum(a))              # 전부
print(np.sum(a, axis=0))      # 열마다 (위아래로)
print(np.sum(a, axis=1))      # 행마다 (좌우로)
k = np.sum(a, axis=1, keepdims=True)
print(k.shape)
print(a / k)                  # 행 합계로 나눠 비율 만들기

# ======== ── 6부 · 가장 큰 값, 그리고 그 자리 (np.min · np.argmax · np.ptp · np.prod)
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(np.min(a), np.max(a))
print(np.argmin(a), np.argmax(a))   # 펼친 번호
r, c = np.unravel_index(np.argmax(a), a.shape)
print(r, c)                         # (행, 열)로
print(np.ptp(a), np.prod(a))

# ======== ── 6부 · 평균, 가운데, 흩어진 정도 (np.mean · np.median · np.std · np.average)
import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(np.mean(a), np.median(a))
print(np.std(a))
print(np.average(a, weights=[1, 1, 1, 1, 6]))  # 마지막 값에 무게

# ======== ── 6부 · 분산의 두 가지와 백분위수 (np.var(ddof=…) · np.percentile)
import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(np.var(a))            # N으로 나눔
print(np.var(a, ddof=1))    # N-1로 나눔
print(np.percentile(a, 25), np.quantile(a, 0.75))

# ======== ── 6부 · 쌓아 가기와 차이 보기 (np.cumsum · np.cumprod · np.diff)
import numpy as np

daily = np.array([1, 2, 3])
print(np.cumsum(daily))      # 누적 판매량
print(np.cumprod(daily))
total = np.array([1, 4, 9])
print(np.diff(total))        # 전날 대비 증가

# ======== ── 6부 · 기울기 어림과 넓이 어림 (np.gradient · np.trapezoid)
import numpy as np

y = np.array([0., 1., 4.])     # x = 0, 1, 2에서의 값
print(np.gradient(y))          # 점마다 기울기
print(np.trapezoid([0, 1, 2], x=[0, 1, 2]))  # 넓이

# ======== ── 7부 · 내적과 길이 (np.dot · np.linalg.norm)
import numpy as np

u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
print(np.dot(u, v))            # 1*4 + 2*5 + 3*6
print(u @ v)                   # 같은 계산
print(np.linalg.norm(u))       # 길이 √14

qty = np.array([3, 5, 2])            # 메뉴별 판매량
price = np.array([4500, 5000, 3000]) # 메뉴별 가격
print(qty @ price)                   # 총매출

# ======== ── 7부 · 외적과 바깥 곱 표 (np.cross · np.outer)
import numpy as np

u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
w = np.cross(u, v)
print(w)
print(np.dot(w, u), np.dot(w, v))   # 수직이면 내적 0
print(np.outer([1, 2], [3, 4]))

# ======== ── 7부 · 행렬곱과 원소별 곱은 다르다 (A @ B · A * B · np.trace)
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print(A @ B)                         # 행렬곱
print(np.matmul(A, B))               # 같은 계산
print(np.einsum("ij,jk->ik", A, B))  # 같은 계산 (아인슈타인 표기)
print(A * B)                         # 자리끼리 곱
print(np.trace(A))                   # 대각선 합

# ======== ── 7부 · 연립방정식 풀기 (np.linalg.det · inv · solve)
import numpy as np

A = np.array([[2., 0.], [0., 4.]])   # 2x + 0y = 6
b = np.array([6., 8.])               # 0x + 4y = 8
print(np.linalg.det(A))
print(np.linalg.inv(A))
x = np.linalg.solve(A, b)
print(x)
print(A @ x)                         # 검산: b와 같아야 함
print(np.linalg.matrix_rank(A), np.linalg.norm(b), np.linalg.cond(A))

# ======== ── 7부 · 고윳값과 특이값 분해 (np.linalg.eig · eigh · svd · pinv)
import numpy as np

A = np.diag([3., 2.])              # x 방향 3배, y 방향 2배
vals, vecs = np.linalg.eig(A)
print(vals)
print(vecs)
print(np.linalg.eigh(A)[0])        # 작은 것부터
U, s, Vh = np.linalg.svd(A)
print(s)
print(U @ np.diag(s) @ Vh)         # 다시 조립하면 A
print(np.linalg.pinv(A))           # 유사역행렬

# ======== ── 8부 · 다시 낼 수 있는 난수 (np.random.default_rng(42))
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(0, 10, size=3))      # 0~9 정수 3개

rng = np.random.default_rng(42)          # 처음부터 다시
print(rng.random(3))                    # 0~1 소수 3개

rng = np.random.default_rng(42)
print(rng.choice([10, 20, 30], 2, replace=False))  # 겹치지 않게 2개
rng = np.random.default_rng(42)
print(rng.permutation(5))               # 0~4 섞기

# ======== ── 8부 · 분포에서 뽑기 (rng.normal · rng.uniform · rng.binomial)
import numpy as np

rng = np.random.default_rng(42)
z = rng.normal(0, 1, 1000)          # 평균 0, 표준편차 1
print(round(z.mean(), 3), round(z.std(), 3))
u = rng.uniform(-1, 1, 5)           # -1~1 고르게 5개
print(u.round(2))
k = rng.binomial(10, 0.5, 3)        # 10번 던져 앞면 수, 3번
print(k)
x = np.array([1, 2, 3])
rng.shuffle(x)                      # 제자리 섞기 (None을 돌려줌)
print(x)

# ======== ── 8부 · 정렬과 자리 찾기 (np.sort · np.argsort · np.searchsorted)
import numpy as np

a = np.array([3, 1, 3, 2])
print(np.sort(a), a)                    # 복사본, 원본 그대로
print(np.argsort(a, kind="stable"))     # 정렬 순서 번호
print(np.searchsorted([1, 3, 5], 4))    # 4를 넣을 자리

# ======== ── 8부 · 집합 계산 (np.unique · union1d · intersect1d · isin)
import numpy as np

a = np.array([3, 1, 3, 2])
print(np.unique(a))
print(np.union1d([1, 2], [2, 3]))
print(np.intersect1d([1, 2], [2, 3]))
print(np.setdiff1d([1, 2], [2, 3]))
print(np.isin(a, [2, 3]))

# ======== ── 8부 · 빈 값과 무한대 다루기 (np.isnan · np.isfinite · np.nanmean · np.nan_to_num)
import numpy as np

a = np.array([1., np.nan, 3., np.inf])
print(np.isnan(a), np.isinf(a))
print(np.isfinite(a))
print(a[np.isfinite(a)])                 # 정상 값만
print(np.nanmean([1, np.nan, 3]))        # nan만 빼고 평균
print(np.nan_to_num(a, nan=0, posinf=9)) # 바꿔 넣기

# ======== ── 8부 · 메모리 속 배열: 뷰와 복사 (a.strides · np.shares_memory · a.copy())
import numpy as np

a = np.arange(6, dtype=np.int32).reshape(2, 3)
print(a.strides)                     # (다음 행, 다음 열) 바이트
print(a.flags["C_CONTIGUOUS"])
b = a[:, ::2]                        # 한 열 건너 하나
print(b.strides, np.shares_memory(a, b))
c = a.copy()
print(np.shares_memory(a, c))
print(np.asfortranarray(a).strides)  # 열 우선으로 놓으면

# ======== ── 8부 · 저장하고 다시 불러오기 (np.save · np.load · np.savetxt · np.loadtxt)
import numpy as np

a = np.array([[1., 10.], [2., 20.], [3., 30.]])
np.save("data.npy", a)
b = np.load("data.npy", allow_pickle=False)   # 안전 설정
print(b.shape)

np.savetxt("data.csv", a, delimiter=",")
c = np.loadtxt("data.csv", delimiter=",")
print(np.mean(c[:, 1]))                       # 둘째 열 평균

with open("gap.csv", "w") as f:
    f.write("1,10\n2,\n3,30\n")               # 빈 값이 있는 파일
g = np.genfromtxt("gap.csv", delimiter=",")
print(g)

# ======== ── 8부 · 자주 만나는 오류와 확인 도구 (오류 읽기 · np.allclose · all · any)
import numpy as np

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
print(0.1 + 0.2 == 0.3, np.allclose([0.1 + 0.2], [0.3]))
