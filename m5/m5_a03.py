n = int(input())
nums = list(map(int, input().split()))

nums.pop(nums.index(max(nums)))
print(max(nums))