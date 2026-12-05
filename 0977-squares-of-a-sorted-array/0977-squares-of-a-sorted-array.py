class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0] * n

        i = 0
        j = n - 1
        last = n - 1

        while i <= j:
            if abs(nums[i]) > abs(nums[j]):
                res[last] = nums[i] ** 2
                i += 1
            else:
                res[last] = nums[j] ** 2
                j -= 1

            last -= 1
        return res
