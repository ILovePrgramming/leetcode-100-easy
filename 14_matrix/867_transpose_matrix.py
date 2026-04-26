"""LeetCode #867 — Transpose Matrix (Easy) | Matrix
COMPLEXITY: Time O(m*n), Space O(m*n)"""
def transpose(matrix):
    return [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]
if __name__ == "__main__":
    assert transpose([[1,2,3],[4,5,6]]) == [[1,4],[2,5],[3,6]]
    print("✓ All tests passed")
