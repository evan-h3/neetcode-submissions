# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        mheap = []
        for i, nlist in enumerate(lists):
            #push first node lists onto heap if valid list
            if nlist:
                heapq.heappush(mheap,(nlist.val, i, nlist))
        
        head = ListNode()
        dummy = head
        while mheap:
            val, i, node = heapq.heappop(mheap)
            head.next = node
            head = head.next
            if node.next:
                heapq.heappush(mheap,(node.next.val, i, node.next))
        
        return dummy.next #head of merged list



        