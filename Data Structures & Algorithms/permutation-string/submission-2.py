class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        w= len(s1)-1

        for i in range(w, len(s2)):
            s= s2[i-w:i]+ s2[i]

            k= sorted(list(s))

            if k == sorted(list(s1)):
                return True

        return False


       