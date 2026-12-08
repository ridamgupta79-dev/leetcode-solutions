class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:

        n = len(cardPoints)
        lsum = 0
        rsum = 0

        if n == k :
            return sum(cardPoints)

        for i in range (0, k) :
            lsum += cardPoints[i]
        maxi = lsum
        rindex = n-1

        for i in range (k-1, -1, -1) :
            lsum -= cardPoints[i]
            rsum += cardPoints[rindex]
            maxi = max(maxi, lsum+rsum)
            rindex -= 1
        
        return maxi