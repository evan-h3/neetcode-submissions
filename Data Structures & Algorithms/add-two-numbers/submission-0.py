# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #loop through both lists and construct node for each digit
        carry = 0
        prev = ListNode()
        head = prev

        while l1 or l2 or carry:
            v1 = l1.val if l1 is not None else 0
            v2 = l2.val if l2 is not None else 0
            sum = v1 + v2 + carry
            val = sum % 10 #get the ones digit
            carry = sum // 10 #get the carry

            newNode = ListNode(val,None) #create node to add
            prev.next = newNode
            prev = newNode

            #advance through the list
            l1 = l1.next if l1 is not None else None
            l2 = l2.next if l2 is not None else None

        return head.next


            

