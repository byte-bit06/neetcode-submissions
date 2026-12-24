class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        import queue
        pq = queue.PriorityQueue()
        dic = {}
        results = []

        for i in nums:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1
            
        
        for j in dic:
            pq.put((dic[j] * -1, j))
        
        for _ in range(k):
            results.append(pq.get()[-1])

        return results

