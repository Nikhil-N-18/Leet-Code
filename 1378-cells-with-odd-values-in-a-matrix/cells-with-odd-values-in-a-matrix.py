class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        mat = [[0]*n for _ in range(m)]
        for i,j in indices:
            for k in range(n):
                mat[i][k] += 1
            for l in range(m):
                mat[l][j] += 1
        cnt = 0
        for i in range(m):
            for j in range(n):
                if mat[i][j] % 2 != 0:
                    cnt += 1
        return cnt