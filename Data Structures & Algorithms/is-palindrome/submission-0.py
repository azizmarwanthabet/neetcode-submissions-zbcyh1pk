class Solution:
    def isPalindrome(self, s: str) -> bool:
        rightStr=""
        liftStr=""
        for  i in range(1,len(s)+1):
            if s[i-1] != " " and s[i-1].isalnum():
                liftStr+=s[i-1]
            if s[-abs(i)] != " " and s[-abs(i)].isalnum():
                rightStr+=s[-abs(i)]
                                                                                 
        if liftStr.lower() == rightStr.lower():
                    
                    return True  
        else:
                                                                                                 
                    return False    