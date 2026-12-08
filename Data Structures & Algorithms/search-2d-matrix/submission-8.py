class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        r = len(matrix)
        l = len(matrix[0])
        for i in range(r):
            for j in range(l):
                if matrix[i][j]==target:
                    return True
        return False