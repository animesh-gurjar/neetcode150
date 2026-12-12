def hasDuplicate(nums: list[int]) -> bool:
    dups = {}
    for i in nums:
         if i in dups:
             return True
         else:
             dups[i] = True
    return False
    
nums = [1,2,3,3]
result = hasDuplicate(nums)
print(result)
