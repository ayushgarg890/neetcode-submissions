class Solution:
    def climbStairs(self, n: int) -> int:
        # if n<=1:
        #     return 1
        # return self.climbStairs(n-1) + self.climbStairs(n-2)

        if n<=2:
            return n

        a,b = 1,2

        for i in range(3,n+1):
            c = a +b
            a = b
            b=c
        
        return c 
        
