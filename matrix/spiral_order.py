def spiral_order(mat):
    if not mat:
        return []
    top, bot = 0, len(mat) - 1
    left, right = 0, len(mat[0]) - 1
    out = []
    while top <= bot and left <= right:
        for c in range(left, right + 1):
            out.append(mat[top][c])
        top += 1
        for r in range(top, bot + 1):
            out.append(mat[r][right])
        right -= 1
        if top <= bot:
            for c in range(right, left - 1, -1):
                out.append(mat[bot][c])
            bot -= 1
        if left <= right:
            for r in range(bot, top - 1, -1):
                out.append(mat[r][left])
            left += 1
    return out


if __name__ == '__main__':
    assert spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    print('ok')
