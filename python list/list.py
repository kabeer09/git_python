nums = [1,2,3,4,5]


print(nums[0])
print(nums[1])
print(nums[-1])
print(len(nums))

nums.append(6)
print(nums)

nums.append(6)
print(nums)


print(sum(nums))

nums.remove(6)
print(nums)

print("max: ",max(nums))
print("min: ",min(nums))
print(nums)
nums.reverse()
print(nums)