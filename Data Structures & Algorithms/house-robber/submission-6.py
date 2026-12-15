class Solution:
    def rob(self, nums: List[int]) -> int:
        #find a way to record the max path at that point. -> like the min stair question (greedy)
        maxs=[0]*len(nums)
        maxed=nums[0]
        for i in range(len(nums)):
            if i <=1:
                maxs[i]=nums[i]
                continue
            elif i==2:
                maxs[i]=maxs[i-2]+nums[i]
                continue
            maxs[i]=max(maxs[i-3]+nums[i],maxs[i-2]+nums[i])
    
        maxed=max(maxs[len(nums)-1],maxs[len(nums)-2])
        return maxed



