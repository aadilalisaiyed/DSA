class Solution:
    def addDigits(self, n: int) -> int:
        ans = n
        while n//10!=0:
            ans=0
            while n>0:
                ans+=(n%10)
                n//=10
            n=ans
        return ans