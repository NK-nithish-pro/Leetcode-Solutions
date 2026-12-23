# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        f=head
        s=head
        
        while f is not None and f.next is not None:
            s=s.next
            f=f.next.next
            if f is s:
                f=head
                break
        if f is None:
            return None
        elif f is head and f.next is None:
            return None


        while f is not None and f is not s:
            f=f.next
            s=s.next
        return f
        
        


        
        
        
        """ current = head
        l=set()
        
        while current is not None:
            if current not in l:
                l.add(current)
            else:
                return current
            current=current.next
            
        return None """