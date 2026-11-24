class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1
        mid = (right+left+1)// 2

        while  left<right:
            mid = (right+left)// 2
            if nums[mid] >= nums[left] and nums[mid] <= nums[right]:
                print(left, mid, right)   
                return nums[left]
            elif nums[mid] >=nums[left] and nums[mid]>= nums[right]:
                left=mid+1
            elif nums[mid]<=nums[left] and nums[mid]<=nums[right]:
                right=mid

        print(left, mid, right)   
        return nums[left]
