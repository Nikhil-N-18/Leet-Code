class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        a = sorted(Counter(s).values())
        res = max(0,len(a)-k)
        return sum(a[:res])