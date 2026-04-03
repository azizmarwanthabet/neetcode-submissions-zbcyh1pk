class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        b=[]
        f=[]
        s=""
        d=""
        for i in range(len(strs)):
            if not strs:
                break
            else:    
              s="".join(sorted(strs[0]))
              for j in range(len(strs)):
                    d="".join(sorted(strs[j]))
                    if s == d:
                        f.append(strs[j])
              for w in f: 
                strs.remove(w) 
              b.append(f)                     
              f=[]
        return b     
                                                                                                                                                                                                                                                                                                                    
a = Solution()   
d = a.groupAnagrams(["act","pots","tops","cat","stop","hat"])    
print(d)  