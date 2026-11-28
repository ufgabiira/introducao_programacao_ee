n = int(input())
nums = list(map(int, input().split()))

def find_lost_num(nums):
    if 1 not in nums:
        return 1
    if n not in nums:
        return n
    for i in range(1, len(nums)):
        if nums[i] != i+1:
            return i+1

lost_num = find_lost_num(nums)

print(lost_num)