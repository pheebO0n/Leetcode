class Solution:
    def toLowerCase(self, s: str) -> str:
        words = [ord(c) for c in s]
        fin = []

        for i,asc in enumerate(words):
            if asc<97 and chr(asc).isalpha():
                words[i] += 32
            fin.append(chr(words[i]))

        return "".join(map(str, fin))