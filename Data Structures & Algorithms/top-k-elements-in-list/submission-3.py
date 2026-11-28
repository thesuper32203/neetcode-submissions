class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {}

        for num in nums:

            freq[num] = freq.get(num, 0) + 1

        heap = [] 

        for num in freq.keys():

            heapq.heappush(heap, (freq[num], num))

            if len(heap) > k:
                heapq.heappop(heap)

        
        results = []

        for i in range(k):
            results.append(heapq.heappop(heap)[1])
        
        return results

        
        


