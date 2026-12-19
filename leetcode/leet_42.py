def trap(h):
    vol = 0
    l = 0
    while h[l] == 0:
        l += 1
    for r in range(l+1, len(h)):
        if h[r] < h[l]:
            continue
        level = min(h[l], h[r])
        l += 1
        while l < r:
            vol += level - h[l]
            l += 1
    r = len(h) -1
    while h[r] == 0:
        r -= 1
    for l in range(r-1, -1, -1):
        if h[l] <= h[r]:
            continue
        level = min(h[l], h[r])
        while r > l:
            vol += level - h[r]
            r -= 1

    return vol


height = [0,1,0,2,1,0,1,3,2,1,2,1]
print(trap(height))