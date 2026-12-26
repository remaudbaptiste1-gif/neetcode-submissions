class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        max_palin = 1
        palin = s[0]
        for k in range(n-1):
            count_odd = 0
            count_even = 0
            s_odd = []
            s_even = []
            k_prime_odd = min(k, n-k-1)
            k_prime_even = min(k, n-k-2)
            for i in range(k_prime_odd+1):
                if s[k-i] == s[k+i]:
                    count_odd +=1
                    s_odd = s[k-i: k+i+1]
                else:
                    break
            for i in range(k_prime_even+1):
                if s[k-i] == s[k+1+i]:
                    count_even += 1
                    s_even = s[k-i: k+i+2]
                else:
                    break
            if max(2*count_odd-1, 2*count_even) > max_palin:
                if count_odd > count_even:
                    max_palin = 2*count_odd-1
                    palin = s_odd
                else:
                    max_palin = 2*count_even
                    palin = s_even
        return palin


                


           
        
        