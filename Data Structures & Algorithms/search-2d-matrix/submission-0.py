class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        

        # for row in matrix:
        #     l, r = 0, len(row)- 1

        #     if target <= row[r]:

        #         while l <= r: 
        #             m = l + ((r - l) // 2)
        #             if target < row[m]:
        #                 r = m - 1
        #             elif target > row[m]:
        #                 l = m + 1
        #             else:
        #                 True

        for row in matrix:

            if target in row:
                return True
        
        return False