from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = [set() for _ in range(n + 1)]
        dict = defaultdict(int)
        for num in nums : 
            current_freq = dict[num]
            freq[current_freq].discard(num)
            dict[num] += 1
            freq[current_freq +1].add(num)
        ans = []
        current = 0
        for i in range(n,-1,-1):
            if current >= k : 
                break
            current += len(freq[i])
            ans.extend(list(freq[i]))
        return ans 