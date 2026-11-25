class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rL =0
        rR =len( matrix)-1

        cL = 0
        cR = len(matrix[0])-1
        if matrix[rR][cR]== target:
            return True
        while rL< rR:
            mid = (rR+rL)//2
            if target == matrix[mid][0] or target ==  matrix[rL][0] or target ==  matrix[rR][0]:
                return True
            elif target <matrix[mid][0] and target > matrix[rL][0]:
                rR = mid-1
            elif target >matrix[mid][0] and target <matrix[rR][0]:
                rL = mid
                rR-=1
            elif target> matrix[rR][0]:
                rL=rR
            else:
                return False

        while cL<cR:
            mid = (cL+cR)//2
            if target == matrix[rR][mid] or target ==  matrix[rR][cL] or target ==  matrix[rR][cR]:
                return True
            elif target <matrix[rR][mid] and target > matrix[rR][cL]:
                cR = mid-1
            elif target >matrix[rR][mid] and target <matrix[rR][cR]:
                cL = mid+1
            else:
                return False
        return False
        