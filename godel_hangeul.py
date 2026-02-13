import math
import sys
import io

# 표준 출력을 UTF-8로 재설정
sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.detach(), encoding='utf-8')

class HangeulGodelPython:
    def __init__(self):
        self.primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
        self.base_code = 0xAC00

    def encode(self, n):
        """숫자를 소인수분해하여 한글 문장으로 변환 (괴델 시퀀스)"""
        if n == 0: return "공"
        res_chars = []
        temp = n
        
        # 3개씩 끊어서 한 글자로 만듦 (2,3,5 / 7,11,13 / ...)
        for i in range(0, len(self.primes), 3):
            vector = []
            for p in self.primes[i:i+3]:
                count = 0
                while temp > 0 and temp % p == 0:
                    count += 1
                    temp //= p
                vector.append(count)
            
            # 지수가 모두 0이면 더 이상 글자 생성 안 함
            if sum(vector) == 0 and temp == 1: break
            
            # 한글 조합 (초, 중, 종성)
            char = chr(self.base_code + (vector[0]%19*588) + (vector[1]%21*28) + vector[2]%28)
            res_chars.append(char)
            
        return "".join(res_chars), temp # (변환된 문장, 남은 나머지)

    def multiply_symbolic(self, s1, s2):
        """기호(문장) 상태에서 지수 합산"""
        max_len = max(len(s1), len(s2))
        res = []
        for i in range(max_len):
            c1 = ord(s1[i]) - self.base_code if i < len(s1) else 0
            c2 = ord(s2[i]) - self.base_code if i < len(s2) else 0
            
            # 각 성분별 합산 (지수 합)
            v1 = [c1//588, (c1%588)//28, c1%28]
            v2 = [c2//588, (c2%588)//28, c2%28]
            rv = [(v1[j] + v2[j]) for j in range(3)]
            
            res.append(chr(self.base_code + (rv[0]%19*588) + (rv[1]%21*28) + rv[2]%28))
        return "".join(res)

# 실행 예시
engine = HangeulGodelPython()
num = (2**10 * 3**5 * 5**2) * (7**3 * 11**1 * 13**4)
code, rem = engine.encode(num)
print(f"숫자 인코딩: {code} (나머지: {rem})")