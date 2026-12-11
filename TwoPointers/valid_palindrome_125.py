class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        text = "".join([char.lower() for char in s if char.isalpha() or char.isalnum()])

        if text == "":
            return True

        i = 0
        j = len(text)-1
        while i < j:
            if text[i] != text[j]:
                return False
            i += 1
            j -= 1
        return True

obj = Solution()
test_cases = [
    "A man, a plan, a canal: Panama",
    "race a car",
    " "
]
for test in test_cases:
    ans = obj.isPalindrome(test)
    print(f"{test} is Palindrome? -> {ans}")