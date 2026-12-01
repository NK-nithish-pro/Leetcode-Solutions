class StockSpanner:

    def __init__(self):
        
        self.prices=[]
        self.span=[]
        

    def next(self, price: int) -> int:
        
       
       
            if self.prices==[]:
                self.prices.append(price)
                
                self.span.append(1)
                return 1
            else:
                count=1
                index=len(self.prices)-1
                i=len(self.span)-1
                while index>=0 and self.prices[index]<=price:
                    
                    if i>=0:
                        index-=self.span[i]
                        count+=self.span[i]
                        i-=self.span[i]
                        

                    
                self.prices.append(price)  
                self.span.append(count) 
                return count 


            


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)