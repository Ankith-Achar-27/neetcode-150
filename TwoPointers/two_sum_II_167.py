class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        my_dict = {}
        for i, num in enumerate(numbers):
            if target - num in my_dict:
                return [my_dict[target - num]+1, i+1]
            my_dict[num] = i
        return []

test_cases = [
    [[2, 7, 11, 15], 9],
    [[2,3,4],6],
    [[-1,0],-1]
]
obj = Solution()
for case in test_cases:
    ans = obj.twoSum(case[0], case[1])
    print(f"{case[0]}: {ans}")