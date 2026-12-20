class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.min_stack:
            self.min_stack.append(value)
        else:
            self.min_stack.append(min(value, self.min_stack[-1]))

    def pop(self) -> None:
            self.min_stack.pop()
            self.stack.pop()

    def top(self) -> int:
            return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]

# Test Case 1
ms = MinStack()
ms.push(-2)
ms.push(0)
ms.push(-3)
print(ms.getMin())  # -3
ms.pop()
print(ms.top())     # 0
print(ms.getMin())  # -2


# Test Case 2
ms = MinStack()
ms.push(5)
print(ms.getMin())  # 5
print(ms.top())     # 5
ms.pop()


# Test Case 3
ms = MinStack()
ms.push(10)
ms.push(5)
ms.push(3)
ms.push(7)
print(ms.getMin())  # 3
ms.pop()
print(ms.getMin())  # 3
ms.pop()
print(ms.getMin())  # 5


# Test Case 4: Duplicate minimum
ms = MinStack()
ms.push(2)
ms.push(1)
ms.push(1)
ms.push(3)
print(ms.getMin())  # 1
ms.pop()
print(ms.getMin())  # 1
ms.pop()
print(ms.getMin())  # 2


# Test Case 5: Negative numbers
ms = MinStack()
ms.push(-5)
ms.push(-10)
ms.push(-2)
ms.push(-20)
print(ms.getMin())  # -20
ms.pop()
print(ms.getMin())  # -10
print(ms.top())     # -2