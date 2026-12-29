class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        n = len(matrix)
        m =len(matrix[0])
        right = m*n -1

        while left <= right:
            mid = (left + right)//2
            r = mid //m
            c = mid%m
            if matrix[r][c] == target:
                return True
            elif matrix[r][c] < target:
                left = mid+1
            else:
                right = mid -1
        return False

        