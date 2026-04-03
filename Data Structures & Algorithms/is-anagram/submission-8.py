from itertools import zip_longest 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        xs=[]
        xt=[]
        for i in s:
            xs.append(i)
        for j in t:
            xt.append(j)
            
        xs.sort()
        xt.sort()
        
        if  xs == xt:
            return True 
        else:
           return False
                                                                                                                    
                                                                                                                                                       
                                                                                                                                                                   
                                                                                                                                                                               
                                                                                                                                                                                           
s = Solution()     
x=s.isAnagram("racecar","carrace")       
print (x)    
                                                                                                                                                                                               
                                                                                                                                            
        