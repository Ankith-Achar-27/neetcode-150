class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        max_count = 0
        for num in seen:
            if num - 1 not in seen:
                curr = num
                length = 1
                while curr + 1 in seen:
                    curr = curr + 1
                    length += 1

                max_count = max(max_count, length)
        return max_count


test_cases = [
    # Basic cases
    [ [100, 4, 200, 1, 3, 2], 4 ],
    [ [0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9 ],

    # Empty and single-element cases
    [ [], 0 ],
    [ [1], 1 ],

    # Duplicates
    [ [1, 2, 2, 3], 3 ],
    [ [1, 1, 1, 1], 1 ],

    # Already consecutive
    [ [1, 2, 3, 4, 5], 5 ],

    # Unordered elements
    [ [9, 1, 4, 7, 3, 2, 6, 5], 7 ],

    # Negative numbers
    [ [-1, -2, -3, 0, 1], 5 ],
    [ [-5, -4, -3, 10, 11], 3 ],

    # No consecutive elements
    [ [10, 30, 50, 70], 1 ],

    # Large gaps
    [ [1, 100, 200, 300, 400], 1 ],

    # Multiple consecutive sequences
    [ [1, 2, 3, 10, 11, 12, 13], 4 ],

    # Mixed positive and negative
    [ [-10, -9, -8, 0, 1, 2, 3], 4 ]
]

obj = Solution()

for nums, expected in test_cases:
    ans = obj.longestConsecutive(nums)
    print(f"Input: {nums}")
    print(f"Output: {ans} | Expected: {expected}")
    print("PASS" if ans == expected else "FAIL")
    print("-" * 40)