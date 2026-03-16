"""Ring Buffer — fixed-size circular buffer."""
class RingBuffer:
    def __init__(self, capacity):
        self.cap = capacity; self.buf = [None]*capacity
        self.head = self.tail = self.size = 0
    def push(self, item):
        self.buf[self.tail] = item
        self.tail = (self.tail + 1) % self.cap
        if self.size == self.cap: self.head = (self.head + 1) % self.cap
        else: self.size += 1
    def pop(self):
        if self.size == 0: raise IndexError("empty")
        item = self.buf[self.head]
        self.head = (self.head + 1) % self.cap; self.size -= 1
        return item
    def peek(self): return self.buf[self.head] if self.size else None
    def __len__(self): return self.size
    def to_list(self):
        return [self.buf[(self.head + i) % self.cap] for i in range(self.size)]

if __name__ == "__main__":
    rb = RingBuffer(3)
    rb.push(1); rb.push(2); rb.push(3)
    assert rb.to_list() == [1, 2, 3]
    rb.push(4)  # overwrites 1
    assert rb.to_list() == [2, 3, 4]
    assert rb.pop() == 2
    assert len(rb) == 2
    print(f"Ring buffer: {rb.to_list()}")
    print("All tests passed!")
