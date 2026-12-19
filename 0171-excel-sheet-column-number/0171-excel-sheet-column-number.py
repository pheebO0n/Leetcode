class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        letter_map = {chr(ord('A') + i): i + 1 for i in range(26)}
        result = 0

        for ch in columnTitle:
            result = result*26 + letter_map[ch]
        
        return result