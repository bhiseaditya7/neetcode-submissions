class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        d = []
    
        for i, num in enumerate(nums):
            # Skip duplicate starting elements safely
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            l = i + 1
            r = len(nums) - 1
            
            while l < r:
                total = num + nums[l] + nums[r]
                
                if total == 0:
                    d.append([num, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # Skip duplicate values for the left pointer
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif total > 0:
                    r -= 1  # Sum is too big, move right pointer left
                else:
                    l += 1  # Sum is too small, move left pointer right
                    
        return d

        