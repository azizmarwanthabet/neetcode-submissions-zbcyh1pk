class Solution:
        def longestConsecutive(self, nums: list[int]) -> int:
                OrderNum={}
                nums.sort() 
                x=1
                i=0
                while i < len(nums):
                    n = nums[i]
                    j =i+1
                    while j < len(nums):
                        if nums[j] == n:
                            nums.pop(j)
                        else:
                            j+=1
                    i+=1     
                if not nums or len(nums) == 1:
                    return len(nums)                                                                                              
                for i in range(len(nums)):
                    if x not in OrderNum:
                        OrderNum[x] = 0     
                    if (nums[i] + 1) in nums:
                        OrderNum[x]+=1        
                    else:
                        OrderNum[x]+=1
                        x+=1
                x = max(OrderNum.values())
                return (x)  
                                                                                                                                                                                                                                                                 
