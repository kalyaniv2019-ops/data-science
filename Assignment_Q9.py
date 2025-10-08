# Corrected Queue Implementation
class Queue:
    def __init__(self, max_size):
        self.items = []
        self.max_size = max_size

    # Enqueue an element
    def enqueue(self, item):
        if self.is_full():
            print("Queue Overflow! Cannot enqueue:", item)
            return
        self.items.append(item)
        print(f"Enqueued: {item}")

    # Dequeue an element
    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow! Queue is empty.")
            return None
        item = self.items.pop(0)  # Remove the first element
        print(f"Dequeued: {item}")
        return item

    # Peek the front element
    def peek(self):
        if self.is_empty():
            print("Queue is empty. Nothing to peek.")
            return None
        return self.items[0]

    # Check if empty
    def is_empty(self):
        return len(self.items) == 0

    # Check if full
    def is_full(self):
        return len(self.items) == self.max_size

    # Display queue
    def display(self):
        print("Queue:", self.items)


# Example usage
if __name__ == "__main__":
    queue = Queue(5)

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    print("Front element:", queue.peek())

    queue.dequeue()
    queue.dequeue()

    print("Is queue empty?", queue.is_empty())

    queue.enqueue(40)
    queue.enqueue(50)
    queue.enqueue(60)
    queue.enqueue(70)  # Should show overflow

    queue.display()
