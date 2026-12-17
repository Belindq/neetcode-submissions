class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # start from the amount, and subtract. search if the difference exists
        # creating a list from 0 to len(coins) and store min # of coins to achive the value of index

        bank = [float("inf")]*(amount+1)
        bank[0]=0
        for i in range( len(bank)):
            for j in coins:
                temp=0
                diff = i-j
                if diff<0:
                    continue
                else:
                    temp=1
                    temp+=bank[diff] 
                bank[i]= min(temp,bank[i])
        if bank[amount]!=float("inf"):
            return bank[amount]
        return -1
                        
                    

                


        


        