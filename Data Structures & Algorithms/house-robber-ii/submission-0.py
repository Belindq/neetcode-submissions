class Solution:
    def rob(self, nums: List[int]) -> int:
        #record the max num of incl the first and exlcud last and vice versa
        last1 = 0
        last2 = 0
        maxnum1=0
        first1 = nums[0]
        first2=0
        maxnum2=0
        for curr in range(len(nums)):
            if curr==0:
                maxnum2=max(first2+nums[curr],first1)
            elif curr==len(nums)-1:
                maxnum1 = max(last2+nums[curr], last1)
            else:
                maxnum1 = max(last2+nums[curr], last1)
                maxnum2=max(first2+nums[curr],first1)
                last2 =last1
                last1=maxnum1
                first2 =first1
                first1=maxnum2
            print("last:", maxnum1, last1, last2, "first:", maxnum2,first1,first2)
        return max(maxnum1,maxnum2)
# max2=2, max1=0

