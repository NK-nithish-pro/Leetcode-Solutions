class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        next=[]
        rem={}
        waiting=[nums2[0]]
        i=1
        while i<len(nums2):
                
                j=len(waiting)-1
                while waiting!=[] and nums2[i]>waiting[j]:
                    if nums2[i]>waiting[j]:
                        rem[waiting[j]]=nums2[i]
                        waiting.pop(j)
                
                    j-=1
                waiting.append(nums2[i])
                i+=1

        if waiting!=[]:
            k=len(waiting)-1
            while waiting!=[]:
                rem[waiting[k]]=-1
                waiting.pop()
                k-=1

        for i in nums1:
            next.append(rem[i])
            
        
        
        
        
        '''for i in nums1:
            found=0
            for j in range(nums2.index(i)+1,len(nums2)):
                if nums2[j]>i:
                    next.append(nums2[j])
                    found=1
                    break                                               //bruteforce
            if found==0:
                next.append(-1)  ''' 
                    
        
        return next
            