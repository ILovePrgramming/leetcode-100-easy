"""
LeetCode #118 — Pascal's Triangle (Easy) | Arrays
PROBLEM: Generate first numRows of Pascal's triangle.
INTUITION: Each row[j] = prev[j-1] + prev[j]. Edges are 1.
COMPLEXITY: Time O(n²), Space O(n²)
"""
def generate(num_rows):
    tri = [[1]]
    for i in range(1, num_rows):
        row = [1]
        for j in range(1, i):
            row.append(tri[i-1][j-1] + tri[i-1][j])
        row.append(1)
        tri.append(row)
    return tri

if __name__ == "__main__":
    assert generate(5) == [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
    print("✓ All tests passed")
