class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = [[]]

        for num in nums:
            new_arr = []
            for res in results:
                # print(res)
                new_arr.append(res)
                new_arr.append(res + [num])
            # print("nearr",new_arr)
            results = new_arr

        return results