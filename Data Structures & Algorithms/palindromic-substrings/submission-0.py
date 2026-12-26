class Solution:
    def countSubstrings(self, s: str) -> int:
        nb_palain = 0
        n = len(s)
        for k in range(n):
            k_even = min(k, n-k-2)
            k_odd =  min(k, n-k-1)
            for i in range(k_odd+1):
                if s[k-i] == s[k+i]:
                    nb_palain +=1
                else:
                    break

            for i in range(k_even+1):
                if s[k-i] == s[k+i+1]:
                    nb_palain +=1
                else:
                    break
        return nb_palain
            
        

        