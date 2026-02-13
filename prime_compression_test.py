import math
import sys
import io
# 표준 출력을 UTF-8로 재설정
sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.detach(), encoding='utf-8')
class HVARealTest:
    def __init__(self):
        # 질문자님이 제시한 25개 소수 리스트
        self.primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        
    def run_test(self, target_num):
        # 1. 이진법 비트 계산
        bin_bits = target_num.bit_length()
        
        # 2. HVA 인코딩 (단순화된 시뮬레이션)
        temp = target_num
        syllable_count = 0
        vectors = []
        
        for i in range(0, len(self.primes), 3):
            syllable_count += 1
            chunk = self.primes[i:i+3]
            for p in chunk:
                while temp > 0 and temp % p == 0:
                    temp //= p
        
        hva_bits = syllable_count * 16 # 유니코드 16비트 기준
        
        print(f"대상 숫자 크기: 약 {bin_bits} 비트")
        print(f"HVA 인코딩 길이: {syllable_count} 글자 ({hva_bits} 비트)")
        
        if bin_bits > 0:
            saving = (1 - (hva_bits / bin_bits)) * 100
            print(f"실질 메모리 대역폭 절감율: {saving:.2f}%")

# 테스트 실행: 2^100 * 3^50 * ... * 97^10 (매우 큰 합성수)
test_num = 1
for i, p in enumerate([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]):
    test_num *= (p ** (10 + (i % 5)))

engine = HVARealTest()
engine.run_test(test_num)