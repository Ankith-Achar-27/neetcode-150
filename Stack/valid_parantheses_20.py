class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char == '(' or char == '[' or char == '{':
                stack.append(char)
            else:
                if stack and stack[-1] == '(' and char == ')':
                    stack.pop()
                elif stack and stack[-1] == '[' and char == ']':
                    stack.pop()
                elif stack and stack[-1] == '{' and char == '}':
                    stack.pop()
                else:
                    return False

        return not stack

test_cases = [
    ("()", True),
    ("()[]{}", True),
    ("(]", False),
    ("([])", True),
    ("([)]", False),
    ("{", False),
    ("]", False),
    ("(((", False),
    ("((()))", True),
    ("", True),
    ("()()", True),
    ("{[]}", True),
    ("{[()]}", True),
    ("[(])", False),
    ("(([]){})", True)
]

solution = Solution()

for s, expected in test_cases:
    result = solution.isValid(s)
    print(f"{s!r}: {result} | Expected: {expected} | {'PASS' if result == expected else 'FAIL'}")