# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        s=head
        f=head
        while f is not None and f.next is not None:
            s=s.next
            f=f.next.next
        #f not  none - odd
        #f is none - even
        prev = None
        if f is not None:
            current = s.next
        else:
            current = s
        while current is not None:
            next_node=current.next
            current.next=prev
            prev=current
            current=next_node    
        
        c=head    
        
        
        
        while prev is not None:
            if c.val==prev.val:
                c=c.next
                prev=prev.next
            else:
                return False
        return True
