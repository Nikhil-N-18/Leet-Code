class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        lsum = 0
        mini = float("inf")
        minii = 0
        for i,j in enumerate(nums):
            lsum += j
            lavg = lsum//(i+1)
            ravg = 0 if i==n-1 else(total-lsum)//(n-i-1)
            diff = abs(lavg-ravg)
            if diff<mini:
                mini = diff
                minii = i
        return minii