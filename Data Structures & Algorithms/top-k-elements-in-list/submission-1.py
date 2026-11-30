class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        dict1={}
        freq = [[] for i in range(len(nums)+1)]

        for i in nums:
            if i in dict1:
                dict1[i]+=1
            else:
                dict1[i]=1
        
        for key,value in dict1.items():
            freq[value].append(key)

        print(freq)
        res=[]
        for i in range(len(freq)-1,0,-1):
            for n in freq[i]:
                res.append(n)
                if len(res)==k:
                    return res

        
        