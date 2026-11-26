def can_sum(nums,target, i=0):
    if target == 0:
        if True:
            return True
    elif i>= len(nums):
       if True:
            return False   
    else:
        return can_sum(nums,target - nums[i], i +1) or can_sum(nums, target, i +1)

print(can_sum([2, 4, 6, 10], target = 16))
print(can_sum([3, 5, 7], target = 12))
        