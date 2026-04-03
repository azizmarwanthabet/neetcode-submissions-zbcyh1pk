class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        b=[]
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        x=0                              
        for key,value in sorted(count.items(), key=lambda x: x[1], reverse=True):                             
            if x == k:
                break 
            b.append(key)
            x+=1 
        return b