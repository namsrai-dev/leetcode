


class Solution:

    def findWords(self, board):
        rows = len(board)
        cols = len(board[0])

        res = []
        visited = set()

        def dfs(r, c, path):
            if r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in visited:
                return

            path.append(board[r][c])
            visited.add((r,c))
            res.append("".join(path))

            dfs(r, c+1, path)
            dfs(r, c-1, path)
            dfs(r+1, c, path)
            dfs(r-1, c, path)

            path.pop()
            visited.remove((r,c))

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, [])

        return res



board = [
    ["a", "b", "c"],
    ["d", "e", "f"],
    ["g", "h", "i"]
]

sol = Solution()
print(sol.findWords(board))