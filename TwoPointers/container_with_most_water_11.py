class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        i = 0
        j = len(height)-1
        while i < j:
            # area = length x height
            l = j - i
            h = min(height[i], height[j])
            area = h*l
            max_area = max(max_area, area)
            if height[i]<height[j]:
                i+=1
            else:
                j-=1

        return max_area

obj = Solution()

test_cases = [
    [[1, 8, 6, 2, 5, 4, 8, 3, 7], 49],  # Example 1
    [[1, 1], 1],                         # Minimum length
    [[4, 3, 2, 1, 4], 16],              # Equal maximum heights
    [[1, 2, 1], 2],                      # Small array
    [[1, 2, 3, 4, 5], 6],               # Increasing heights
    [[5, 4, 3, 2, 1], 6],               # Decreasing heights
    [[1, 1, 1, 1], 3],                  # All equal heights
    [[2, 3, 4, 5, 18, 17, 6], 17],      # Larger height near right
    [[1, 3, 2, 5, 25, 24, 5], 24],      # Tall bars
    [[10, 1, 1, 1, 10], 40],            # Maximum at both ends
    [[2, 2, 2], 4],                      # Three equal heights
    [[1, 100, 1, 1, 1, 100, 1], 400]      # Tall bars with gaps
]

for i, (height, expected) in enumerate(test_cases, start=1):
    result = obj.maxArea(height)
    print(f"Test {i}: Output = {result}, Expected = {expected}, "
          f"Pass = {result == expected}")