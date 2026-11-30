class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer=[0]*len(temperatures)
        
        waiting=[]
        i=0
        while i<len(temperatures):
            
            while waiting!=[] and temperatures[i]>temperatures[waiting[-1]] :
                
                if temperatures[waiting[-1]]<temperatures[i]:
                    answer[waiting[-1]]=i-waiting[-1]
                    waiting.pop()
                    
            waiting.append(i)   
            
            
            i+=1
        
        return answer