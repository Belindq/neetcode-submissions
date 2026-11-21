class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numMap= defaultdict(int)
        maxlen=0
        for n in nums:
            if n in numMap:
                continue
            else:
                numMap[n]+=1
            if n-1 in numMap:
                left = n-numMap[n-1]
            else:
                left =n
            if n+1 in numMap:
                right = n+numMap[n+1]
            else:
                right = n
            new_len = right-left+1
            numMap[right]=new_len
            numMap[left]=new_len
            maxlen = max(new_len,maxlen)
        return maxlen



        