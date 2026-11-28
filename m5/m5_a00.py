n = int(input())
nums = list(map(int, input().split()))

sum = 0
for i in range(min(5, len(nums))):
    sum += nums[i]

print(sum)
