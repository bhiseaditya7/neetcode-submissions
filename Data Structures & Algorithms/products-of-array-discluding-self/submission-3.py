class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n= len(nums)
        pre= [1]* n
        suff = [1]*n
        output = [1]*n
        for i in range(1,n):

            pre[i]= nums[i-1]* pre[i-1]


        for j in range(n-2,-1,-1):
            suff[j]= nums[j+1]*suff[j+1]

        for k in range(n):
            output[k]= pre[k]* suff[k]

        return output



