class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        ans = []
        for i in range(0,n) :
            if i > 0 and nums[i] == nums[i-1] : 
                continue
            target = - nums[i] 
            start = i + 1
            end = n - 1 
            while start < end : 
                if nums[start] + nums[end] == target :
                    ans.append([nums[start],nums[end],nums[i]])
                    start += 1 
                    end -= 1
                    while start < n and nums[start] == nums[start-1] : 
                        start += 1
                    while end >= 0  and nums[end] == nums[end+1]  : 
                        end -= 1
                elif nums[start] + nums[end] > target :
                    end -= 1 
                else :
                    start += 1 
        return ans 