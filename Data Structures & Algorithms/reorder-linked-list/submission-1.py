# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #use fast and slow pointer to get to second half of list
        fast, slow = head.next, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #now reverse the second half of list
        mid = slow.next
        slow.next = None
        prev = None
        while mid:
            temp = mid.next
            mid.next = prev
            prev = mid
            mid = temp

        #prev now holds the head of the reversed linked list
        #merge the two lists alternately
        head2 = prev #head of reversed list
        while head2:
            future = head.next
            future2 = head2.next
            head.next = head2
            head.next.next = future

            head = future
            head2 = future2
            

