class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        

    def get(self, key: int) -> int:
        node = self.cache.get(key, None)
        if node is None:
            return -1
        self._remove(node)
        self._add_front(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            while len(self.cache) + 1 > self.capacity:
                node = self.tail.prev
                self._remove(node)
                del self.cache[node.key]
            
            node = Node(key, value)
            self._add_front(node)
            self.cache[key] = node
        else:
            node = self.cache[key]
            node.val = value
            self._remove(node)
            self._add_front(node)
    

    def _add_front(self, node: Node) -> None:
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        


class Node:
    def __init__(self, key: int = -1, val: int = -1, prev: Node | None = None, nxt: Node | None = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = nxt

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
