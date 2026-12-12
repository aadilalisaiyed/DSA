class Solution:
    def mySqrt(self, a: int) -> int:
        
        if a == 0:
            return 0
            
        low = 0.0
        high = float(a)
        tol=1e-10
        while (high - low) > tol:
            mid = (low + high) / 2.0
            if mid * mid < a:
                low = mid
            else:
                high = mid
                
        return int((low + high) / 2+ 1e-9)