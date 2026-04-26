"""LeetCode #733 — Flood Fill (Easy) | Matrix / DFS
INTUITION: DFS from starting pixel, change all connected same-color pixels.
COMPLEXITY: Time O(m*n), Space O(m*n)"""
def flood_fill(image, sr, sc, color):
    orig = image[sr][sc]
    if orig == color: return image
    rows, cols = len(image), len(image[0])
    def dfs(r, c):
        if r<0 or c<0 or r>=rows or c>=cols or image[r][c] != orig: return
        image[r][c] = color
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)
    dfs(sr, sc)
    return image
if __name__ == "__main__":
    assert flood_fill([[1,1,1],[1,1,0],[1,0,1]], 1, 1, 2) == [[2,2,2],[2,2,0],[2,0,1]]
    print("✓ All tests passed")
