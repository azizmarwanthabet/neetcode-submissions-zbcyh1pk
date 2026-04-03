class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        resultArr =[]
        result=0
        tepValue=0
        for i in  tokens:
            if i in "+-*/":
                if resultArr:
                    for  j in range(1):
                        if  i == "+":
                            result = resultArr.pop() + resultArr.pop()
                        ##############    
                        elif i == "-":  
                                tepValue = resultArr.pop()
                                result = resultArr.pop() - tepValue
                        ##############    
                        elif i == "*":
                                result = resultArr.pop() * resultArr.pop()
                        ##############
                        elif i == "/":  
                                tepValue = resultArr.pop()
                                result = int(resultArr.pop() / tepValue)
                        ############## 
                    resultArr.append(int(result)) 
                    result = 0
            else:
                resultArr.append(int(i))   
        return resultArr[0]             