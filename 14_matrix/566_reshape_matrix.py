"""LeetCode #566 — Reshape the Matrix (Easy) | Matrix
COMPLEXITY: Time O(m*n), Space O(m*n)"""
def matrix_reshape(mat, r, c):
    m, n = len(mat), len(mat[0])
    if m * n != r * c: return mat
    flat = [mat[i][j] for i in range(m) for j in range(n)]
    return [flat[i*c:(i+1)*c] for i in range(r)]
if __name__ == "__main__":
    assert matrix_reshape([[1,2],[3,4]], 1, 4) == [[1,2,3,4]]
    print("✓ All tests passed")
