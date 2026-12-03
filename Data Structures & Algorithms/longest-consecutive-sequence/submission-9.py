class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        u = set(nums)
        res = 0
        for num in nums:

            if num - 1 not in u:
                con = 1

                while num + con in u:
                    con += 1
            
                res = max(res, con)
        
        return res