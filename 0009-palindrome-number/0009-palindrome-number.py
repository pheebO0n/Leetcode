class Solution:
    def isPalindrome(self, x: int) -> bool:
        check = str(x)[::-1]
        
        if check == str(x):
            return True
        else:
            return False