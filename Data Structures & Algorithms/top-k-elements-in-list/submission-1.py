from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = [[] for _ in range(n + 1)]
        dict = defaultdict(int)
        for num in nums : 
            dict[num] += 1
        for idx , val in dict.items() :
            freq[val].append(idx) 
        ans = []
        current = 0
        for i in range(n,-1,-1):
            if current >= k : 
                break
            current += len(freq[i])
            ans.extend(freq[i])
        return ans 