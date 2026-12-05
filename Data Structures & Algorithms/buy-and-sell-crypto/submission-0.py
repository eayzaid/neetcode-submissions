class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # it is better to buy stockes low and sell high
        # if we encounter any stock that is low then the current candidate , we just update the candidate stock we buy with it 
        maxProfit = -1
        currentCandidateToBuy = 0
        currentCandidateToSell = 1
        n = len(prices)
        while currentCandidateToSell < n : 
            if prices[currentCandidateToSell] < prices[currentCandidateToBuy] : 
                currentCandidateToBuy = currentCandidateToSell
            else : 
                maxProfit = max(maxProfit , prices[currentCandidateToSell] - prices[currentCandidateToBuy])
            currentCandidateToSell += 1
        return maxProfit if maxProfit > 0 else 0 