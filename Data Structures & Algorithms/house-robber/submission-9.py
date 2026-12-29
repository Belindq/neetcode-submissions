class Solution:
    def rob(self, nums: List[int]) -> int:
        maxsum =0
        prev1 = 0
        prev2=0
        for n in range(len(nums)):
            maxsum = max(prev1+nums[n], prev2)
            prev1 = prev2
            prev2 =maxsum
            
        return maxsum