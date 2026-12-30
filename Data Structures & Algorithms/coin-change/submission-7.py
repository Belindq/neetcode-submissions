class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        change = defaultdict(int)
        for i in coins:
            change[i]+=1
        for n in range(amount+1):
            if n in change:
                continue
            else:
                for c in coins:
                    if n-c in change and n-c>0:
                        if change[n]!=0:
                            change[n]=min(change[n],change[n-c]+change[c])
                        else:
                            change[n]=change[n-c]+change[c]
        print(change)
        if change[amount]!=0:
            return change[amount] 
        elif amount ==0:
            return 0
        return -1
                    

        