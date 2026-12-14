class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        number = int(''.join(map(str, digits)))
        
        # Add 1 to the number
        number += 1
        
        # Convert the number back to a list of digits
        return [int(digit) for digit in str(number)]