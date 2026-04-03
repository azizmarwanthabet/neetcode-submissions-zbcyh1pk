class Solution:

    def encode(self, strs: List[str]) -> str:
        encodeStr = ""
        p =""
        for i in strs:
            for j in i:
                x=ord(j)
                p+="".join(f"\\x{int(x):02x}")
            encodeStr+=p+"\'"
            p=""
        return  encodeStr   
    def decode(self, s: str) -> List[str]:
      decodeStr=""
      decode = []
      decodeList=[]
    
      for j in s:
        if j != "'":
            decodeStr +=j                    
        else:
            decode.append(decodeStr)
            decodeStr=""
      for g in decode:
           n = g.split("\\x")[1:]
           decodeList.append("".join(chr(int(p,16)) for p in n ))
      return decodeList