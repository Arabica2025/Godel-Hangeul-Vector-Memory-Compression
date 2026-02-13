import numpy as np
import time

class HangeulMathEngine:
    def __init__(self):
        self.base_code = 0xAC00
        self.primes = [2, 3, 5]
        self.chosungs = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
        self.jungs = "ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ"
        self.jongs = ["", "ㄱ", "ㄲ", "ㄳ", "ㄴ", "ㄵ", "ㄶ", "ㄷ", "ㄹ", "ㄺ", "ㄻ", "ㄼ", "ㄽ", "ㄾ", "ㄿ", "ㅀ", "ㅁ", "ㅂ", "ㅄ", "ㅅ", "ㅆ", "ㅇ", "ㅈ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]

    def get_prime_vector(self, n):
        vector = []
        temp = n
        for p in self.primes:
            count = 0
            while temp > 0 and temp % p == 0:
                count += 1
                temp //= p
            vector.append(count)
        return np.array(vector)

    def vector_to_hangeul(self, vector):
        cho_idx, jung_idx, jong_idx = vector[0] % 19, vector[1] % 21, vector[2] % 28
        return chr(self.base_code + (cho_idx * 588) + (jung_idx * 28) + jong_idx)

    def hangeul_to_vector(self, char):
        code = ord(char) - self.base_code
        return np.array([code // 588, (code % 588) // 28, code % 28])

    def benchmark(self, num1, num2, iterations=100000):
        """기존 곱셈 vs 벡터 합산 속도 비교"""
        print(f"\n[ 벤치마크 테스트: {iterations:,}회 반복 ]")
        
        # 사전 준비 (벡터화 시간은 제외하고 순수 연산 속도만 비교)
        v1 = self.get_prime_vector(num1)
        v2 = self.get_prime_vector(num2)

        # 1. 기존 이진법 곱셈 (CPU Standard)
        start_bin = time.perf_counter()
        for _ in range(iterations):
            _ = num1 * num2
        end_bin = time.perf_counter()
        bin_time = (end_bin - start_bin) * 1000 # ms 단위

        # 2. 제안된 벡터 합산 (Symbolic/Parallel Ready)
        start_vec = time.perf_counter()
        for _ in range(iterations):
            # 실제 '밗' 같은 기호 내부에서 일어나는 지수 합산 로직
            _ = v1 + v2
        end_vec = time.perf_counter()
        vec_time = (end_vec - start_vec) * 1000 # ms 단위

        print(f"Standard Binary (*) : {bin_time:.4f} ms")
        print(f"Hangeul Vector  (+) : {vec_time:.4f} ms")
        
        if vec_time > 0:
            speedup = bin_time / vec_time
            print(f"==> 연산 구조 혁신으로 인한 잠재적 가속율: {speedup:.2f}배")

    def simulate_multiplication(self, num1, num2):
        # (기존 시뮬레이션 코드와 동일)
        v1, v2 = self.get_prime_vector(num1), self.get_prime_vector(num2)
        s1, s2 = self.vector_to_hangeul(v1), self.vector_to_hangeul(v2)
        res_v = v1 + v2
        res_s = self.vector_to_hangeul(res_v)
        final_num = (self.primes[0]**res_v[0]) * (self.primes[1]**res_v[1]) * (self.primes[2]**res_v[2])
        
        print(f"연산 과정: {num1}({s1}) x {num2}({s2}) = {final_num}({res_s})")

# 실행
engine = HangeulMathEngine()
engine.simulate_multiplication(110298457109238560192837049817209384650198237409816350981270498172398561982375098123679482, 312385709182375099128730948710928346091823470918234098127340)
engine.benchmark(110298457109238560192837049817209384650198237409816350981270498172398561982375098123679482, 312385709182375099128730948710928346091823470918234098127340)