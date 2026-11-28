n = int(input())
nums = list(map(int, input().split()))

sum = 0
for i in range(n):
    sum += nums[i]

media_a = sum/n
print(f"{media_a:.2f}")