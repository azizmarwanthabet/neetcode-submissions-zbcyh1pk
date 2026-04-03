class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #correctNums =[]
        for i in range (len(nums)):
            for j in range (i+1,len(nums)):
                 if (nums[i] + nums[j]) == target:
                    return [i,j]
                    #correctNums.append(i)
                   # correctNums.append(j)
        #if not correctNums:
        return []
        #return correctNums
x = Solution() 
y = x.twoSum([3,4,2,6,5],7)
