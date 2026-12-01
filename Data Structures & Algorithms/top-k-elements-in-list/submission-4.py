class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = {}

        for num in nums:

            count[num] = count.get(num, 0) + 1

        heap = []

        for key in count.keys():
            heapq.heappush(heap, (count[key] * -1, key))
            
        results = []
        for i in range(k):
            results.append(heapq.heappop(heap)[1])
            if len(results) == k:
                break
        
        
        

        return results