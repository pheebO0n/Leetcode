class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        so = sorted(strs)
        ans = ""
        for a,b in zip(so[0], so[-1]):
            if a != b:
                break
            ans += a
        return ans