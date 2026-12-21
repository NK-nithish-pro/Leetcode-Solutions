# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        
        c1=headA
        c2=headB
        
        while c1 is not c2 :
            
            c1=c1.next if c1 is not None else headB
            c2=c2.next if c2 is not None else headA

        return c1
        
        """ c1=headA
        c2=headB
        l1=0
        l2=0
        while c1 is not None:
            l1+=1
            c1=c1.next
        while c2 is not None:
            l2+=1
            c2=c2.next
        c1=headA
        c2=headB
        l=l2-l1 if l2>l1 else l1-l2
        if l1<l2:
            
            while l>0:
                c2=c2.next
                l-=1
        else:
            while l>0:
                c1=c1.next
                l-=1


        while c1 is not None and c2 is not None:
            if c1 is c2:
                return c1
            else:
                c1=c1.next
                c2=c2.next
        return None """