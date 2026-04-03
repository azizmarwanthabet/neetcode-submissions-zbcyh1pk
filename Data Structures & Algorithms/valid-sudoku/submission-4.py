class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        y1=0
        x1=3
        y2=0
        x2=3
        x=0  
        b=[]
        #######
        if len(board) == 9:
            for i in board:
                if len(i) == 9:
                    for j in i:
                        if j > str(9):
                            return False    
                else: 
                    return False
                                                                                                                             
        else:
            return False 
        #######
        for i in range (len(board)):
            for j in range(len(board[i])):
                for g in range(j+1,len(board[i])):
                    if board[i][j] == board[i][g] and board[i][j] !="." :
                           
                            return False
                                                           
        ##########   
        for g in range(9):
            for i in range(len(board)):
                for j in range (i+1,len(board)):
                    if board[i][x] == board[j][x] and board[i][x] != "."  :
                                        
                            return False                                             
            x+=1    
                                                                
        #########
        for g in range(9):        
            for i in range(y2,x2):
                for j in range(y1,x1):
                    if board[i][j]!=".":
                        b.append(board[i][j])
            for h in range(len(b)):
                for k in range(h+1,len(b)):
                    if b[h] == b[k]:
                        return False
            b=[]
            if x1 == 9:
                y1=0
                x1=3
                y2+=3
                x2+=3
                                                                                                                                                                        
            else:    
                y1+=3
                x1+=3  


                                                                                                                                                                                                                                                                                                                                                                                                                
        ########## 
        return  True 


