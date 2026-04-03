def rle_encode(s):
    if not s:
        return ''
    out = []
    cur, count = s[0], 1
    for ch in s[1:]:
        if ch == cur:
            count += 1
        else:
            out.append(f'{cur}{count}')
            cur, count = ch, 1
    out.append(f'{cur}{count}')
    return ''.join(out)
