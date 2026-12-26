
from functools import cache

class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        memo = {}
        if s[0]==0:
            return 0
        def df(k):
            if k in memo:
                return memo[k]
            if k==0:
                return 1
            if k==1:
                if s[0] == "0":
                    return 0
                else :
                    return 1
            total = 0
            if 10<=int(s[k-2: k])<=26:
                total += df(k-2)
            if s[k-1]!="0":
                total+= df(k-1)
            memo[k] = total
            return memo[k]
        return df(n)
            

                
            
            
         
            
            
            
             
                
            
         