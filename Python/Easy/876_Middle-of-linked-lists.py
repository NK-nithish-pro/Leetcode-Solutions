# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        s=head
        f=head
        while f is not None and f.next is not None:
            s=s.next
            f=f.next.next
            
        return s
    '''#Bruteforce
        current=head
        count=0
        while current is not None:
            count+=1
            current = current.next
            
        
        current = head

        for i in range((count//2)):
            current = current.next
            
        
        return current'''