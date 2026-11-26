class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
            final=[]
            Intervals=sorted(intervals)
            prev=Intervals[0]
            for x in range(1,len(Intervals)):
                pair=Intervals[x]
                if prev[1]>=pair[0]:
                    prev=[min(prev[0],pair[0]),max(prev[1],pair[1])]
                else:
                    final.append(prev)
                    prev=pair
            final.append(prev)
            return final    
            
            