# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(-1,head)

        #to land left at the prev node before target start left at None
        l, r = dummy, head 
        for i in range(n):
            r = r.next
        
        #loop to find node to remove
        while r:
            l = l.next
            r = r.next

        l.next = l.next.next #remove that node

        return dummy.next #return head


        
