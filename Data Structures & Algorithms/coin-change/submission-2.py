class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # start from the amount, and subtract. search if the difference exists
        # creating a list from 0 to len(coins) and store min # of coins to achive the value of index

        bank = [0]*(amount+1)
        for i in range( len(bank)):
            if i in coins:
                bank[i]=1
            else:
                for j in coins:
                    temp=0
                    diff = i-j
                    if diff<0:
                        continue
                    elif diff < i and bank[diff]!=0:
                        temp=1
                        temp+=bank[diff] 
                    elif bank[diff]!=0:
                        temp=2
                    else:
                        continue
                    if bank[i]!=0:
                        bank[i]= min(temp,bank[i])
                    else:
                        bank[i]=temp
                    
        print(bank)
        if amount ==0:
            return 0
        elif bank[amount]:
            return bank[amount]
        return -1
                        
                    

                


        


        