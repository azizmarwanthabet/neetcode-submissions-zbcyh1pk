class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        MultNums=[]
        x=1
        for i in range(len(nums)):
            n=nums[i]
            nums[i]=1
            for j in range (len(nums)):
                x*=nums[j]
            MultNums.append(x)
            nums[i] = n   
            x=1
        return MultNums