digit_num = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
}

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []

        if not digits:
            return []

        def backtrack(i, s):
            if len(s) == len(digits):
                res.append(s)
                return

            for j in digit_num[digits[i]]:
                backtrack(i+1, s+j)

        backtrack(0, "")

        return res