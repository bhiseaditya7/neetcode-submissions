class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l=0
        r=len(numbers)-1
        k=[]

        while l<r:
            if numbers[l]+ numbers[r]== target:
                k.append(l+1)
                k.append(r+1)
                return k
            elif numbers[l]+ numbers[r] < target:
                l+=1
            else:
                r-=1
        
        return k

       