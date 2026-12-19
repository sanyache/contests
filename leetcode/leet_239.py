from collections import deque

def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    n = len(nums)
    dq = deque()
    for i in range(k):
        while dq and nums[i] > dq[-1]:
            dq.pop()
        dq.append(nums[i])
    rez = [dq[0]]
    l = 0
    for r in range(k, n):
        while dq and nums[r] > dq[-1]:
            dq.pop()
        dq.append(nums[r])
        if nums[l] == dq[0]:
            dq.popleft()
        l += 1
        rez.append(dq[0])

    return rez

nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(maxSlidingWindow(nums, k))