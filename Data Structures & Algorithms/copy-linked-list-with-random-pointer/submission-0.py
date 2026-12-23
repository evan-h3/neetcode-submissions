"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #construct a hashmap to pair old nodes to new ones 
        hashmap = {}
        temp = head
        while temp:
            hashmap[temp] = Node(temp.val,None,None)
            temp = temp.next

        #now use the hashmap to correctly connect the new list
        for node, copy in hashmap.items():
            copy.next = hashmap.get(node.next) #returns None if not found (edge case of last node doesnt have a valid next node)
            copy.random = hashmap.get(node.random)
        
        return hashmap.get(head) #returns the corresponding head of the copied list

