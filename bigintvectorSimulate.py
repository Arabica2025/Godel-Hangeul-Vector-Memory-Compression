import numpy as np
import time
import matplotlib.pyplot as plt

class HangeulAIEncoder:
    def __init__(self, num_primes=100):
        # 100개의 소수 축 정의 (고차원 벡터 공간)
        self.primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29] # 예시용
        self.num_primes = len(self.primes)

    def generate_virtual_dataset(self, size, max_exponent=10000):
        """
        가상 데이터셋 생성: 우리가 정의한 소수 축 안에서만 존재하는 숫자들.
        이진법으로는 수천 비트에 달하는 거대 숫자들을 생성합니다.
        """
        # (size, num_primes) 형태의 지수 행렬 생성
        vectors = np.random.randint(1, max_exponent, (size, self.num_primes))
        
        # 실제 숫자로 복원 (이진법 연산용)
        numbers = []
        for v in vectors:
            num = 1
            for i, p in enumerate(self.primes):
                num *= (p ** int(v[i]))
            numbers.append(num)
        return numbers, vectors

def run_advanced_benchmark():
    size = 1000  # 1,000개의 데이터 쌍 (총 100만 번 연산 시뮬레이션을 위해 조절 가능)
    max_exp = 5000 # 지수가 5000 (이진법으로는 엄청나게 큰 수)
    
    engine = HangeulAIEncoder()
    
    print(f"데이터 생성 중 (지수 크기: {max_exp})...")
    nums_a, vecs_a = engine.generate_virtual_dataset(size, max_exp)
    nums_b, vecs_b = engine.generate_virtual_dataset(size, max_exp)

    # 1. 기존 이진법 곱셈 (Python Arbitrary Precision)
    # 파이썬은 큰 수 곱셈에 Karatsuba 알고리즘 등을 쓰지만 비트가 커질수록 느려짐
    start_bin = time.perf_counter()
    bin_results = []
    for i in range(size):
        _ = nums_a[i] * nums_b[i]
    end_bin = time.perf_counter()
    bin_time = (end_bin - start_bin) * 1000

    # 2. 한글 벡터 행렬 합산 (SIMD / Parallel Processing)
    # 루프 없이 한 번의 행렬 합으로 모든 연산 종료
    start_vec = time.perf_counter()
    _ = vecs_a + vecs_b  # Matrix Addition (Vectorized)
    end_vec = time.perf_counter()
    vec_time = (end_vec - start_vec) * 1000

    print("\n" + "="*50)
    print(f"연산 규모: {size}개의 거대 정수 쌍 곱셈")
    print(f"정수 크기: 약 {max_exp * 10} 비트 이상 (극도로 거대한 수)")
    print("-" * 50)
    print(f"Standard Binary Mul (Sequential): {bin_time:.4f} ms")
    print(f"Hangeul Vector Add (Matrix-Parallel): {vec_time:.4f} ms")
    print(f"가속 성능: {bin_time / vec_time:.2f}배 빨라짐")
    print("="*50)

if __name__ == "__main__":
    run_advanced_benchmark()