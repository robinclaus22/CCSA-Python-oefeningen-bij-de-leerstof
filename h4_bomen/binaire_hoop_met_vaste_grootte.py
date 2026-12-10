class BinaryHeap:

    def __init__(self, max_size=10):
        self.heap = [None] * max_size
        self.max_size = max_size # optioneel  

    def is_empty(self):
        return self.heap[0] is None
    
    def get_min_elem(self):
        return self.heap[0]

    def insert_elem(self, item):
        pass

    def remove_min_elem(self):
        pass

    def __str__(self):
        return str(self.heap)

heap = BinaryHeap()
print(heap.is_empty())
heap.insert_elem(3)
heap.insert_elem(2)
heap.insert_elem(1)
print(heap)