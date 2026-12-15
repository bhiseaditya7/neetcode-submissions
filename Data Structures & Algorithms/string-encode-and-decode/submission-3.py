# class Solution:

#     def encode(self, strs: List[str]) -> str:

#         if strs==[""]:
#             print("ok")
#             return '-1'
#         key=1
#         for i,a in enumerate(strs):
           
#             strs[i]= "".join(chr(ord(char)+key) for char in a)

#         k=" ".join(strs)
#         print("k is",k)
#         return k

        

#     def decode(self, s: str) -> List[str]:
#         if s=='-1':
#             print("in")
#             return [""]
#         key=1
#         s=s.split()
#         for j,b in enumerate(s):
#             s[j]="".join(chr(ord(char)-key) for char in b)
#             # print("\t")

#         return s


from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        # Handle the empty list constraint distinctly
        if not strs:
            return "EMPTY_LIST_SIGNAL"
            
        key = 1
        # Create a copy or modify safely to avoid mutating input reference if needed
        encoded_strs = list(strs)
        
        for i, a in enumerate(encoded_strs):
            encoded_strs[i] = "".join(chr(ord(char) + key) for char in a)

        # Join using a unique, non-printable ASCII character instead of a space
        k = chr(1).join(encoded_strs)
        return k

    def decode(self, s: str) -> List[str]:
        # Handle the empty list signal
        if s == "EMPTY_LIST_SIGNAL":
            return []
            
        key = 1
        # Split exactly by our custom non-printable delimiter
        # Using split(chr(1)) guarantees it preserves empty strings like [""] properly
        s_list = s.split(chr(1))
        
        for j, b in enumerate(s_list):
            s_list[j] = "".join(chr(ord(char) - key) for char in b)

        return s_list
