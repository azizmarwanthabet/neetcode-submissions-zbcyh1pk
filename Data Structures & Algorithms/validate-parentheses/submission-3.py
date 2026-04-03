class Solution:
    def isValid(self, s: str) -> bool:
        liftStr="([{"
        rjghtStr=")]}"
        liftArr=[]
        righArr=[]
        count = 0
        for i in range(0,len(s)):
            for j in range(i+1,len(s)):
                if s[j] in rjghtStr and s[j-1] in liftStr :
                    righArr.insert(0,s[j])
                else:
                    break    
            if s[i] in liftStr:
                liftArr.append(s[i])
            elif s[i] in rjghtStr  and s[i] not in righArr:
                righArr.append(s[i])
        #################            
        if len(liftArr) == len(righArr) :
            for i in range(1,len(liftArr)+1):
                lift=ord((liftArr[-abs(i)]))
                right=ord(righArr[(abs(i)-1)])
                if lift == (right-1) or lift == (right-2) :
                    count+=1
                else:
                    continue                                                         
        else:
            return False  
        #############
        if count == len(liftArr):
            return True
        else:
            return False   
                                                                                        
            
                 

            
        
       
            
    
            
    
    
                
        
             
