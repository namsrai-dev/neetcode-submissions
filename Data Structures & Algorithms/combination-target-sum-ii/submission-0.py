class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        candidates.sort()
        print(candidates)
        def backtrack(i, arr, total):
            if total > target:
                return
            elif total == target:
                res.append(arr.copy())
                return 

            for idx in range(i, len(candidates)):

                if idx > i and candidates[idx] == candidates[idx-1]:
                    continue
                arr.append(candidates[idx])
                backtrack(idx+1, arr, candidates[idx]+total)    
                arr.pop()
    
        
        backtrack(0, [], 0)

        return res
