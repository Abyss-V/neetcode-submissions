class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        water_i = [h for h in height]
        j = i+1

        while j < len(height)-1:
            if water_i[i]!=0 and water_i[j] < water_i[i]:
       
                water_i[j] += water_i[i] - water_i[j]
                
          
            i+=1
            j+=1
        i = len(height) - 1
        j = len(height) - 2
        sm_j = 0
    
        water_j = [h for h in height]
        while j >0:
            if water_j[i]!=0 and water_j[j] < water_j[i]:
                was = water_j[j]
                diff  = water_j[i] - water_j[j]
                water_j[j] += diff
                if water_i[j] < water_j[j]:
                    
                    water_j[j] = water_i[j]
                    sm_j += water_i[j] - was
                   
                else:
                    sm_j += diff
                   
                
                
            i-=1
            j-=1
        
        
       
        return sm_j

# time: O(n) ; space: O(n)