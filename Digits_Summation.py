inp = input()
nums = inp.split()
# print(nums) # returns  a list if input : 12 23
x = int(nums[0])
y = int(nums[1])
x = x%10
y= y%10
print(x+y)