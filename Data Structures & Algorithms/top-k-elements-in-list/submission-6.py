class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {}

        for num in nums:

            freq[num] = freq.get(num, 0) + 1
        
        heap = []

        for key, value in freq.items():

            heapq.heappush(heap, (value * -1, key))
        
        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])


        return res