"""LeetCode #463 — Island Perimeter (Easy) | Matrix
INTUITION: Each land cell contributes 4 - 2*(shared edges with neighbors).
COMPLEXITY: Time O(m*n), Space O(1)"""
def island_perimeter(grid):
    peri = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1:
                peri += 4
                if r > 0 and grid[r-1][c] == 1: peri -= 2
                if c > 0 and grid[r][c-1] == 1: peri -= 2
    return peri
if __name__ == "__main__":
    assert island_perimeter([[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]) == 16
    print("✓ All tests passed")
