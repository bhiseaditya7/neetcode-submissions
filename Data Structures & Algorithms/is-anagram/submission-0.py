class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        a= len(s)
        b= len(t)
        if a!= b:
            return False

        p=list(s)
        q=list(t)
        p.sort()
        q.sort()

        for i in range(a):
            if p[i]!=q[i]:
                return False

        return True
        