class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        i,j = 0,0
        max_length = 0
        while j < len(s):
            if s[j] not in seen:
                length = j - i + 1
                max_length = max(max_length, length)
                seen.add(s[j])
                j+=1
            else:
                seen.remove(s[i])
                i+=1

        return max_length

test_cases = [
    ("abcabcbb", 3),
    ("bbbbb", 1),
    ("pwwkew", 3),
    ("", 0),
    ("a", 1),
    ("abcdef", 6),
    ("aab", 2),
    ("dvdf", 3),
    ("abba", 2),
    ("tmmzuxt", 5),
    ("au", 2),
    ("anviaj", 5)
]

solution = Solution()

for s, expected in test_cases:
    result = solution.lengthOfLongestSubstring(s)

    print(f"Input: {s!r}")
    print(f"Output: {result}, Expected: {expected}")
    print("PASS" if result == expected else "FAIL")
    print("-" * 35)