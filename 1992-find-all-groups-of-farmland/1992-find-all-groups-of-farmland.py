class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans = []
        if not land or len(land) == 0:
            return ans

        row, col = len(land), len(land[0])
        for i in range(row):
            for j in range(col):
                if land[i][j] == 0:
                    continue

                farmland = [i, j]
                a, b = i, j
                while a+1 < row and land[a+1][j] == 1:
                    a += 1

                while b+1 < col and land[i][b+1] == 1:
                    b += 1

                farmland.append(a)
                farmland.append(b)
                ans.append(farmland)

                for p in range(i, a+1):
                    for q in range(j, b+1):
                        land[p][q] = 0

        return ans


