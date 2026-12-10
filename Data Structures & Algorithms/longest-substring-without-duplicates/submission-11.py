class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen =set()
        left =0
        length=1
        for right in range(len(s)):
            
            if s[right] in seen:                  

                while s[right] in seen and left<=right:
                    seen.discard(s[left])
                    left+=1
            seen.add(s[right])  
   
            length=max(length,right-left+1)
        if s:
            return length
        else:
            return 0
            
            



        