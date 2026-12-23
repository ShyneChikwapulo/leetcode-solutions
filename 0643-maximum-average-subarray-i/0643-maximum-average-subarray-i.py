class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n = len(nums)
        currSum = 0

        for i in range(k):
            currSum += nums[i]
        maxAVG = currSum / k

        for i in range(k, n):
            currSum += nums[i]
            currSum -= nums[i-k]

            average = currSum / k
            maxAVG = max(maxAVG, average) 

        return maxAVG   

        