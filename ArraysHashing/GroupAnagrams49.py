class Solution(object):
    def groupAnagrams(self, strs):

        my_dict = {}
        for st in strs:
            s = ''.join(sorted(st))
            # Approach: 1
            # if s not in my_dict:
            #     my_dict[s] = [st]
            # else:
            #     my_dict[s].append(st)

            # Approach: 2
            my_dict.setdefault(s, []).append(st)

        return list(my_dict.values())

solution = Solution()
print(solution.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))  #[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
print(solution.groupAnagrams([""]))  #[['']]
print(solution.groupAnagrams(["a"]))  #[['a']]