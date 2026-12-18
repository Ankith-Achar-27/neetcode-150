class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

test_cases = [
    ([-1, 0, 3, 5, 9, 12], 9, 4),
    ([-1, 0, 3, 5, 9, 12], 2, -1),
    ([5], 5, 0),
    ([5], -5, -1),
    ([1, 2, 3, 4, 5], 1, 0),
    ([1, 2, 3, 4, 5], 5, 4),
    ([2, 5], 5, 1),
    ([2, 5], 2, 0),
    ([-10, -5, 0, 5, 10], 0, 2),
    ([1, 3, 5, 7, 9, 11, 13], 8, -1)
]

solution = Solution()

for nums, target, expected in test_cases:
    result = solution.search(nums, target)
    print(result == expected, result, expected)