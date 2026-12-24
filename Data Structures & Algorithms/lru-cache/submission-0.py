class ListNode:
    def __init__(self,key=None,value=None,prev=None,next=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.hashmap = {}
        self.capacity = capacity
        self.head = ListNode()
        self.tail = ListNode()

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add(self, node):
        self.tail.prev.next = node
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
            self.add(self.hashmap[key])
            return self.hashmap[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.remove(self.hashmap[key])
            self.add(self.hashmap[key])
            self.hashmap[key].value = value
        else:
            self.hashmap[key] = ListNode(key,value)
            self.add(self.hashmap[key])

        if len(self.hashmap) > self.capacity:
            lru_key = self.head.next.key
            self.remove(self.hashmap[lru_key])
            del self.hashmap[lru_key]

        
