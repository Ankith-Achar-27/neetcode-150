class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        # Approach 1:
        # if len(s) != len(t):
        #     return False
        # return sorted(s) == sorted(t)

        # Approach 2:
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