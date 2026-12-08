class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:

        n = len(nums)
        presum = []
        suffsum = []
        count = 0
        mini = float("inf")
        result = 0

        for i in range(0, n) :
            count += nums[i]
            presum.append(count)
        count = 0
        for i in range(n-1, -1, -1) :
            count += nums[i]
            suffsum.append(count)

        for i in range(0, n) :
            left = presum[i] // (i+1)

            if i == n-1 :
                right = 0
            else :
                right = suffsum[n-i-2] // (n-i-1)
            
            diff = abs(left-right)

            if diff < mini :
                mini = diff
                result = i
        
        return result



        



