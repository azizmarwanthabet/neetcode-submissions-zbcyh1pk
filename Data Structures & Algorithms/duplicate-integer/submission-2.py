class Solution:
     def hasDuplicate(self, nums:list=[]) -> bool:
         Ns = True
         for i in range(len(nums)):
             for j in range(i+1,len(nums)):
                 if nums[i] == nums[j]:
                     Ns = False
                     return True
         if Ns:
             return False
x = Solution()
y = x.hasDuplicate([1,2,3,3])
print (y)