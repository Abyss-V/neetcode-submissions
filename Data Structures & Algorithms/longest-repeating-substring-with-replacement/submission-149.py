class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        mx = 0
    
    
        l = 0
        r = 0
        while r < len(s):
            count[s[r]] += 1

            while ((r-l+1) - max(count.values())) > k:
                count[s[l]] -= 1
                l+=1
                
            print(l,r)
            mx = max(mx,r-l+1)
            
            
            
            r+=1
       
            
        

        return mx
        