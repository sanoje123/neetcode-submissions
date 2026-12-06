class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res  = []
        codes = {"2":"abc",
                  "3":"def",
                  "4":"ghi",
                  "5":"jkl",
                  "6":"mno",
                  "7":"pqrs",
                  "8":"tuv",
                  "9":"wxyz"}

    
        def backtracking( i, curComb):
            if len(digits)==len(curComb):
                res.append(curComb)
                return

            for c in codes[digits[i]]:
                backtracking(i+1, curComb + c)

        if digits:
            backtracking(0, "")

        return res


