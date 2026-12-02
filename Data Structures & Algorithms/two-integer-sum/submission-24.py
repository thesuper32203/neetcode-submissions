class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        a = {}

        for i in range(len(nums)):

            a[nums[i]] = i 
        

        r = 0

        for i in range(len(nums)):

            diff = target - nums[i]

            if diff in a and a[diff] != i:
                return [i, a[diff]]

        return []