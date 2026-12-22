# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []
        temp = head
        while temp:
            nodes.append(temp)
            temp = temp.next

        if len(nodes) == 1:
            return None
        elif len(nodes) == n:
            return head.next

        prev = nodes[len(nodes) - n - 1]
        toRemove = nodes[len(nodes) - n]
        prev.next = toRemove.next

        return head
