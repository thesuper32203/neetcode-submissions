class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        u = {}

        for index, number in enumerate(nums):

            u[number] = index
        
        for index, number in enumerate(nums):

            diff = target - number

            if diff in u and u[diff] != index:
                return [index, u.get(diff)]
        
        return []