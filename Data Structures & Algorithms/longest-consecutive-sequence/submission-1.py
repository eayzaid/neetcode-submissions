class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
        for num in nums :
            if num + 1 in dict : 
                dict[num] = num + 1
            else : 
                dict[num] = None
            if num - 1 in dict : 
                dict[num - 1] = num

        seen = set()
        ans = -1
        max_from_start = {}

        for idx in dict.keys() :

            if idx in seen : 
                continue
            seen.add(idx)
            current = idx
            step = 1

            while current in dict and dict[current] != None : 
                current += 1
                if current in max_from_start : 
                    step += max_from_start[current]
                    break
                else :
                    seen.add(current)
                    step += 1

            max_from_start[idx] = step
            ans = max(ans , step)
        
        return ans if ans >= 0 else 0

