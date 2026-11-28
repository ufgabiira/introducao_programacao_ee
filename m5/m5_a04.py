n = int(input())
nums = list(map(int, input().split()))

for i in range(n):
    nums[i] = max(0, nums[i])

print(*nums)
