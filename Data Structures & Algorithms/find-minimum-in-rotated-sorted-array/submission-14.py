class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        if nums[r] >= nums[l]:
            return nums[l]

        while l < r:
            if r - l == 1 and nums[r] < nums[l]:
                return nums[r]
            
            mid = (r+l) // 2

            if nums[mid] > nums[l]:
                l = mid
            else:
                r = mid 
        