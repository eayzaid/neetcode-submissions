import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.arr = []
        self.size = 0
        self.k = k 
        heapq.heapify(self.arr)
        for i in range(0,len(nums)):
            if i < k  :  
                heapq.heappush(self.arr,nums[i])
                self.size += 1
                continue
            heapq.heappushpop(self.arr,nums[i])
            self.size += 1

    def add(self, val: int) -> int:
        if self.size >= self.k: 
            heapq.heappushpop(self.arr,val)
        else : 
            heapq.heappush(self.arr,val)
            self.size += 1
        return self.arr[0]
        
