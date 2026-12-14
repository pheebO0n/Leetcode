import math

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
        # Check if log2(n) is an integer
        return math.log2(n).is_integer()