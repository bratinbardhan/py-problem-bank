def rotate_cw(mat):
    n = len(mat)
    for i in range(n):
        for j in range(i + 1, n):
            mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
    for row in mat:
        row.reverse()
    return mat


if __name__ == '__main__':
    assert rotate_cw([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
    print('ok')
