class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            if token not in '+-*/':
                stack.append(int(token))
            elif token == '+':
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(num1 + num2)
            elif token == '-':
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(num1 - num2)
            elif token == '*':
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(num1 * num2)
            elif token == '/':
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(int(num1 / num2))

        return stack[-1]

sol = Solution()

test_cases = [
    (["2", "1", "+", "3", "*"], 9),
    (["4", "13", "5", "/", "+"], 6),
    (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
    (["10", "6", "-"], 4),
    (["6", "-132", "/"], 0),
    (["-7", "2", "/"], -3),
    (["7", "-2", "/"], -3),
    (["-7", "-2", "/"], 3),
    (["5", "-3", "*"], -15),
    (["18", "3", "2", "*", "/"], 3)
]

for i, (tokens, expected) in enumerate(test_cases, 1):
    result = sol.evalRPN(tokens)
    status = "PASS" if result == expected else "FAIL"

    print(f"Test {i}: {status}")
    print(f"Input:    {tokens}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print("-" * 40)