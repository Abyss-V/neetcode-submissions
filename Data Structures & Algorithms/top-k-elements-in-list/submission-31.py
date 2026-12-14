class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = defaultdict(int)
        m = 0
        for n in nums:
            c[n] += 1
            m = max(m,c[n])
        res = [[] for _ in range(m)]
        for key,v in c.items():
            res[v-1].append(key)
   
        r = []
        j = len(res)-1
        while k:
            if k == 0:
                break
      
            if k > len(res[j]): 
                    k = k - len(res[j])
                    r += res[j]
            else:
                    k -= len(res[j][-k:])
                    r += res[j][-k:]
            j-=1

            
            
        return r
    

