# Stack Implementation
class Stack:
    def __init__(self, max_size):
        self._stack = []          # Internal list to store stack elements
        self._max_size = max_size # Maximum capacity of the stack

    # Push an element onto the stack
    def push(self, item):
        if self.is_full():
            print("Stack Overflow! Cannot push:", item)
        else:
            self._stack.append(item)
            print(f"Pushed: {item}")

    # Pop an element from the stack
    def pop(self):
        if self.is_empty():
            print("Stack Underflow! Stack is empty.")
            return None
        else:
            item = self._stack.pop()
            print(f"Popped: {item}")
            return item

    # Peek the top element
    def peek(self):
        if self.is_empty():
            print("Stack is empty. Nothing to peek.")
            return None
        else:
            return self._stack[-1]

    # Check if the stack is empty
    def is_empty(self):
        return len(self._stack) == 0

    # Check if the stack is full
    def is_full(self):
        return len(self._stack) == self._max_size

    # Display the stack
    def display(self):
        print("Stack:", self._stack)


# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    stack = Stack(5)  # Stack with maximum size 5

    # Push elements
    stack.push(10)
    stack.push(20)
    stack.push(30)

    # Peek top element
    print("Top element:", stack.peek())

    # Pop elements
    stack.pop()
    stack.pop()

    # Check if empty
    print("Is stack empty?", stack.is_empty())

    # Push more elements
    stack.push(40)
    stack.push(50)
    stack.push(60)
    stack.push(70)  # Should show overflow message

    # Display final stack
    stack.display()
