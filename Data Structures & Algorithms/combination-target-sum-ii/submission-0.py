class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []
        def backtracking(pos, cur, total):
            if target == total:
                res.append(cur.copy())
                return
            
            if total > target or pos >= len(candidates):
                return
            prev = -1
            for i in range(pos, len(candidates)):
                if candidates[i] == prev:
                    continue
                cur.append(candidates[i])
                backtracking(i + 1, cur, total + candidates[i])
                cur.pop()
                prev = candidates[i]

        backtracking(0, [], 0)
        return res
