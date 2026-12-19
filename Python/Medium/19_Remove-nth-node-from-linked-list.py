# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        l=head
        r=head
        i=0
        while i<n:
            r=r.next
            i+=1
        
        while r is not None and r.next is not None:
            l=l.next
            r=r.next
        
        if r is None and l==head:
            head=head.next
        else:
            l.next=l.next.next
        

        return head
        
        
        
        """ length=0
        current=head
        while current is not None:
            length+=1
            current=current.next
        current = head
        pos=length-n
        
        i=1
        if n==length:
            head=head.next
            return head
        while current is not None:
            if i==pos:
                
                current.next=current.next.next 
                
            current=current.next
            i+=1
        return head """