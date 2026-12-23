class Solution:
    def reverseVowels(self, s: str) -> str:
#        s_vowel = ["a", "e", "i", "o", "u"]
#        l_vowel = ["A", "E", "I", "O", "U"]
#        sto_vow = []
#        s_c = s.copy()

        #using set are more faster 
        vowel = set("aeiouAEIOU")
        char = list(s)
        left, right = 0, len(s)-1 

        # twopoiinter
        while left<right:
            #we need only vowel for swapping so using while until find the right alphabet
            while left<right and char[left] not in vowel:
                left += 1
            while left<right and char[right] not in vowel:
                right -= 1
            char[left], char[right] = char[right], char[left]
            left += 1
            right -= 1

        return "".join(map(str, char))