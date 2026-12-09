class Solution:
    def findLucky(self, arr: list[int]) -> int:
        freq = {}
        for i in arr:
            freq[i] = freq.get(i,0)+1
        ans = -1
        for i,count in freq.items():
            if i==count:
                ans = max(ans,i)
        return ans