import math

class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <=  1:
            return False

        t_sum = 1
        for i in range(2, int(math.isqrt(num)+1)):
            if num%i == 0:
                t_sum += i
                t_sum += num//i
        
        return t_sum == num