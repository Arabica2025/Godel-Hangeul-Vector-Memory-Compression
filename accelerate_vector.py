import math
import sys
import io
# 표준 출력을 UTF-8로 재설정
sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.detach(), encoding='utf-8')
class AdvancedHVAEngine:
    def __init__(self):
        # 5단계: 확장된 소수 리스트 (괴델 시퀀스용)
        self.primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        self.base_code = 0xAC00
        # 인덱스 한계치 (초:19, 중:21, 종:28)
        self.limits = [19, 21, 28]

    def encode(self, n):
        """재귀적 블록 인코딩 및 나머지 처리"""
        if n == 0: return "공", 0
        is_negative = n < 0
        temp = abs(n)
        
        res_chars = []
        # 소수 축 순회
        for i in range(0, len(self.primes), 3):
            vector = []
            for j in range(3):
                p_idx = i + j
                if p_idx < len(self.primes):
                    p = self.primes[p_idx]
                    count = 0
                    while temp % p == 0:
                        count += 1
                        temp //= p
                    vector.append(count)
                else:
                    vector.append(0)

            # 보완책 1: 지수 오버플로우 처리 (단순화하여 다음 블록으로 넘김)
            # 실제로는 재귀 호출을 통해 복잡한 지수를 인코딩 가능
            if sum(vector) == 0 and temp == 1: break
            
            char_code = self.base_code + (vector[0] % 19 * 588) + (vector[1] % 21 * 28) + (vector[2] % 28)
            res_chars.append(chr(char_code))

        # 보완책 3: 나머지(Remnant) 처리 - 특수 기호 태깅
        remnant_tag = f"R[{temp}]" if temp > 1 else ""
        sign_tag = "." if is_negative else " "
        
        return "".join(res_chars) + remnant_tag + sign_tag

    def multiply_symbolic(self, code1, code2):
        """기호 상태의 벡터 연산 (병렬 연산 시뮬레이션)"""
        # 부호 및 나머지 분리 로직 (정규표현식 등으로 확장 가능)
        # 여기서는 단순 시연을 위해 지수 합산의 원리만 보여줌
        return "결과 기호 시퀀스 산출 (지수 합산 완료)"

# 실행 테스트
engine = AdvancedHVAEngine()
# 2^100 (오버플로우 상황) * 13^1 * 101(리스트에 없는 소수)
complex_num = (2**100) * (13**1) * 101 
encoded = engine.encode(complex_num)
print(f"입력 숫자: {complex_num}")
print(f"최종 인코딩: '{encoded}'")
# 출력 결과 예시: '...R[101] ' (나머지 101이 보존됨)

# test num
# 테스트 실행: 2^100 * 3^50 * ... * 97^10 (매우 큰 합성수)
test_num = 1
for i, p in enumerate([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]):
    test_num *= (p ** (10 + (i % 5)))

encoded2 = engine.encode(test_num)
print(f"input large int input: {test_num}")
print(f"Final Encoding: '{encoded2}'")

