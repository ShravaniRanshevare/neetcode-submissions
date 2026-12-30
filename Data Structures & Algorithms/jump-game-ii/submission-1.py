class Solution:
    def jump(self, nums: List[int]) -> int:
        #min jumps
        #n-1
        n = len(nums)
        dp = [float("inf")]*len(nums)
        dp[-1] = 0
        for i in range(n-2,-1,-1):
            end = min(n,i+nums[i]+1)
            #min end u can reach we know that i can reach min ye
            for j in range(i+1,end):
                dp[i] = min(dp[i],1+dp[j])
        
        return dp[0]