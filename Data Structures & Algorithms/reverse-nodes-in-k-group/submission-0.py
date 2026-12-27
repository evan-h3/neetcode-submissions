# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        arr = []
        #add nodes to arr
        while head:
            arr.append(head)
            head = head.next
        
        #look through k nodes at a time and reverse in the arr
        for i in range(0,len(arr),k):
            if i+k-1 < len(arr):
                l,r = i, i+k-1
                while l<r:
                    arr[l], arr[r], = arr[r], arr[l] #reverse two indexes
                    l+=1
                    r-=1
        
        #build the reversed list
        for i in range(len(arr)-1):
            arr[i].next = arr[i+1]
        
        arr[-1].next = None #set last node next to none

        return arr[0] #return head of reversed list
