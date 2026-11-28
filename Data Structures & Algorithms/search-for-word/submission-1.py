class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        dim1 = len(board)
        dim2 = len(board[0])

        directions = [[0, 1], [1, 0], [-1, 0], [0, -1]]

        visited = set()

        def dfs(d1, d2, poz):
            if poz == len(word):
                return True

            if (d1 > dim1 - 1) or (d1 < 0) or (d2 > dim2 - 1) or (d2 < 0) or ((d1, d2) in visited) or (word[poz] != board[d1][d2]):
                return False

            visited.add((d1, d2))

            for d in directions:
                if dfs(d1 + d[0], d2 + d[1], poz + 1):
                    return True

            visited.remove((d1, d2))
                
            return False


        for d1 in range(dim1):
            for d2 in range(dim2):
                if dfs(d1, d2, 0):
                    return True

        return False
