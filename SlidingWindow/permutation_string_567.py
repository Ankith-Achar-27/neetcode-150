class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
           return False
        else:
           return self.helper(s1,s2)

    @staticmethod
    def helper(l1, l2):
        freq1 = [0] * 26
        freq2 = [0] * 26
        for c in l1:
            freq1[ord(c) - ord('a')] += 1

        n = len(l1)
        for i in range(n):
            freq2[ord(l2[i]) - ord('a')] += 1

        left, right = 0, n - 1
        while right < len(l2):
            if freq1 == freq2:
                return True
            freq2[ord(l2[left]) - ord('a')] -= 1
            left += 1
            right += 1
            if right < len(l2):
                freq2[ord(l2[right]) - ord('a')] += 1
        return False




test_cases = [
    ("ab", "eidbaooo", True),
    ("ab", "eidboaoo", False),
    ("adc", "dcda", True),
    ("hello", "ooolleoooleh", False),

    ("abc", "abc", True),
    ("abc", "cba", True),
    ("a", "a", True),

    ("a", "b", False),
    ("a", "ba", True),
    ("a", "bbbba", True),

    ("abcd", "abc", False),
    ("abc", "ab", False),

    ("aab", "eidbaaooo", True),
    ("aab", "eidboaoo", False),
]

for s1, s2, expected in test_cases:
    result = Solution().checkInclusion(s1, s2)
    status = "PASS" if result == expected else "FAIL"
    print(f"{status} | s1={s1!r}, s2={s2!r}, expected={expected}, got={result}")