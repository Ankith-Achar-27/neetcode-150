class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict = {}
        for i,num in enumerate(nums):
            if target - num in dict:
                return [dict[target-num],i]
            else:
                dict[num] = i
        return []

solution = Solution()
print(solution.twoSum([2,7,11,15],9))
print(solution.twoSum([3,2,4],6))
print(solution.twoSum([3,3],6))