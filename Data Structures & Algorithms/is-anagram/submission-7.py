from itertools import zip_longest 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        xs=[]
        xt=[]
        for i,j in zip_longest(s,t):
            xs.append(i)
            xt.append(j)
            
        for g in xs:
            if g in xt:
                xt.remove(g)
        
        if  len(xt) == 0:
            return True 
        else:
           return False
                                                                                                                    
                                                                                                                                                       
                                                                                                                                                                   
                                                                                                                                                                               
                                                                                                                                                                                           
s = Solution()     
x=s.isAnagram("racecar","carrace")       
print (x)    
                                                                                                                                                                                               
                                                                                                                                            
        