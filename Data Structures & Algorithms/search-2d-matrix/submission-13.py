class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n, m = len(matrix), len(matrix[0])
        i, j = 0, n * m - 1

        while i <= j:
            middle = (i + j) // 2

            k, l = middle // m, middle % m
            if matrix[k][l] == target:
                return True
            elif matrix[k][l] < target:
                i = middle + 1
            else:
                j = middle - 1

        return False