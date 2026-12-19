# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        l1=list1
        l2=list2 
        dummy=ListNode(0)
        current=dummy
        while (l1 is not None) and (l2 is not None):
            if l1.val>l2.val:
                current.next=l2
                current=current.next
                l2=l2.next
            else:
                current.next=l1
                current=current.next
                l1=l1.next
        if l1 is None:
            if current is not None:
                current.next=l2
            
            return dummy.next    
        if l2 is None:
            if current is not None:
                current.next=l1
            
            return dummy.next


        """ l1=list1
        l2=list2 
        head=None
        current=None
        while (l1 is not None) and (l2 is not None):
            if l1.val>l2.val:
                if head is None:
                    head = l2
                    current=l2
                    l2=l2.next
                else:
                    current.next=l2
                    current=current.next
                    l2=l2.next
            else:
                if head is None:
                    head = l1
                    current=l1
                    l1=l1.next
                else:
                    current.next=l1
                    current=current.next
                    l1=l1.next
        if l1 is None:
            if current is not None:
                current.next=l2
            if head is None:
                head = l2
            return head    
        if l2 is None:
            if current is not None:
                current.next=l1
            if head is None:
                head = l1
            return head """

        

    
        
        
        
        
        
        """ if list1 is None:
            return list2
        elif list2 is None:
            return list1
        
        else:
            values=[]
            l1=list1
            l2=l1
            while l1 is not None:
                l2=l1
                l1=l1.next
            l2.next=list2

            head=list1
            current=head
            
            while current is not None:
                values.append(current.val)
                current=current.next
            current=head
            values.sort()
            i=0
            while current is not None:
                current.val=values[i]
                current=current.next
                i+=1
            return head """
                
           
            
                        

                
            