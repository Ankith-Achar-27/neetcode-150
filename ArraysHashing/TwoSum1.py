class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}
        for i,num in enumerate(nums):
            if target - num in seen:
                return [seen[target-num],i]
            else:
                seen[num] = i
        return []

solution = Solution()
print(solution.twoSum([2,7,11,15],9))
print(solution.twoSum([3,2,4],6))
print(solution.twoSum([3,3],6))