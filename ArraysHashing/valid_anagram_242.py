class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}

        for char in s:
            if char not in freq:
                freq[char] = 1
            else:
                freq[char] += 1

        for char in t:
            if char not in freq:
                return False
            else:
                freq[char] -= 1

        for num in freq.values():
            if num != 0:
                return False

        return True

solution = Solution()
print(solution.isAnagram("anagram", "nagaram"))
print(solution.isAnagram("rat", "car"))