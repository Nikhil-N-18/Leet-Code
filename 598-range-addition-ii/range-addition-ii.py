class Solution:
    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:
        if len(ops) == 0:
            return m*n
        mini = float('inf')
        mini1 = float('inf')
        for i in ops:
            mini = min(mini,i[0])
            mini1 = min(mini1,i[1])
        return mini*mini1