class Solution:
    def rob(self, nums: List[int]) -> int:
        #find a way to record the max path at that point. -> like the min stair question (greedy)
        maxs=[0]*len(nums)
        maxed=nums[0]
        for i in range(len(nums)):
            if i <=1:
                maxs[i]=nums[i]
                maxed=max(maxed,maxs[i])
                continue
            elif i==2:
                maxs[i]=maxs[i-2]+nums[i]
                maxed=max(maxed,maxs[i])
                continue
            maxs[i]=max(maxs[i-3]+nums[i],maxs[i-2]+nums[i])
            maxed=max(maxed,maxs[i])
        
        return maxed



