class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        my_dict = {}
        for st in strs:
            s = ''.join(sorted(st))
            my_dict.setdefault(s, []).append(st)

        return list(my_dict.values())

solution = Solution()
print(solution.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))  #[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
print(solution.groupAnagrams([""]))  #[['']]
print(solution.groupAnagrams(["a"]))  #[['a']]