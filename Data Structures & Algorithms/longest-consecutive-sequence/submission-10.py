class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        unique = set(nums)

        longest = 0

        for num in nums:

            curr = 0

            if num - 1 not in unique:
                curr = 1
                while num + curr in unique:
                    curr += 1
                longest = max(curr, longest)
        
        return longest
