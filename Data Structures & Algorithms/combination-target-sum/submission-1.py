class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(i, total_sum, arr):
            if total_sum == target:
                res.append(arr.copy())
            elif total_sum > target:
                return

            for i in range(i, len(nums)):
                arr.append(nums[i])
                backtrack(i, total_sum+nums[i], arr)
                arr.pop()

        for i in range(len(nums)):
            backtrack(i, nums[i], [nums[i]])

        return res