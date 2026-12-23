from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=Counter(nums)
        heap=[(count,num) for num, count in freq.items()]
        heapq.heapify(heap)
        
        for i in range(len(heap)-k):
            heapq.heappop(heap)
        
        return [num for count,num in heap]



        
        