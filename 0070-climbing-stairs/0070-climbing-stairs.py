class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1          # W(0), W(1)
        for _ in range(n - 1):
            a, b = b, a + b
        return b