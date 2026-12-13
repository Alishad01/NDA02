class Solution:
    def findMin(self, nums: List[int]) -> int:
        ans = nums[0]
        left, right = 0, len(nums) - 1

        if nums[left] < nums[right]:
            return ans
     
        while left <= right:    
            mid = (left + right) // 2
            ans = min(ans, nums[mid])

            if nums[mid] > nums[left]:
                left = mid + 1
            else:
                right = mid - 1
        return ans