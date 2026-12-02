class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        seen = set()
        ans = []
        for i in range(0,n) :
            target = - nums[i] 
            start = 0 if i != 0 else 1
            end = n - 1 if i != n - 1 else n - 2
            while start < end : 
                if nums[start] + nums[end] == target :
                    key = "_".join(map(str, sorted([nums[start], nums[end], nums[i]])))
                    if key in seen :
                        start += 1 if start + 1 != i else 2
                        end -= 1 if end - 1 != i else 2
                        continue
                    seen.add(key)
                    ans.append([nums[start],nums[end],nums[i]])
                elif nums[start] + nums[end] > target :
                     end -= 1 if end - 1 != i else 2
                else :
                    start += 1 if start + 1 != i else 2
        return ans 