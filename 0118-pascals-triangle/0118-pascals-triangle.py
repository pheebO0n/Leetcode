import math

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        #1 created nested list that compact of small one the size of of large list is n
            # and we named large list L_pas
            # and we named small list as s_pas

        #2 from #1 then we must create nest loop of i and j
        
        #3 the s_pas is created by append list form combinatoric of i_C_j

        siz_pas  = numRows # this is size of pascal triangle
        l_pas = [[1]] # this is nested list
        for i in range(1,siz_pas):
            s_pas = []
            for j in range(i+1):
                s_pas.append(math.comb(i,j))
            l_pas.append(s_pas)

        return l_pas

        # the amount, countable inside a list is important
        # O(n^2) not sure abt speed
                