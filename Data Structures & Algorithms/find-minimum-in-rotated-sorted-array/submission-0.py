class Solution:
    def findMin(self, nums: List[int]) -> int:
        while nums[0] > nums[-1]:
            temp = []
            temp.append(nums[-1])
            temp += nums[:-1]
            nums = temp
        low = 0
        high = len(nums)
        mini = 99999999999
        while low < high:
            mid = (low + high) // 2
            mini = min(nums[mid], mini)
            low, high = 0, mid
        return mini