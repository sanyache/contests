
def pretty(arr):
    n = len(arr)
    left = [0] * n
    right = [0] * n
    stack = [0]
    for r in range(1, n):
        while stack and arr[r] > arr[stack[-1]]:
            stack.pop()

        if stack:
            if arr[r] > arr[r-1]:
                left[r] = r - stack[-1] -1
            else:
                left[r] = 0
        else:
            left[r] = r
        stack.append(r)

    stack = [n-1]
    for l in range(n-2, -1, -1):
        while stack and arr[l] > arr[stack[-1]]:
            stack.pop()
        if stack:
            if arr[l] > arr[l+1]:
                right[l] = stack[-1] - l -1
            else:
                right[l] = 0
        else:
            right[l] = n-1-l
        stack.append(l)
    rez = [right[i] + left[i]  for i in range(n)]

    return rez

n, k = map(int, input().split())
nums = [int(x) for x in input().split()]
result = pretty(nums)
s = sum(result[:k])
max_sum = s
for i in range(k, n):
    s += result[i] - result[i-k]
    max_sum = max(max_sum, s)
print(max_sum)