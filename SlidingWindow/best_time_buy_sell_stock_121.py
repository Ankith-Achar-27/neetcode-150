class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        i = 0
        j = i + 1
        while j < len(prices):
            if prices[i]>=prices[j]:
                i = j
            else:
                max_profit = max(max_profit, prices[j]-prices[i])

            j += 1
        return max_profit

test_cases = [
    ([7, 1, 5, 3, 6, 4], 5),
    ([7, 6, 4, 3, 1], 0),
    ([1, 2], 1),
    ([2, 4, 1], 2),
    ([3, 3, 3, 3, 3], 0),
    ([1, 5, 2, 8, 3, 10], 9),
    ([10, 1, 2, 3, 4, 5], 4),
    ([5, 4, 3, 2, 10], 8),
    ([2, 1, 2, 1, 2], 1),
    ([100], 0)
]

obj = Solution()

for prices, expected in test_cases:
    result = obj.maxProfit(prices)
    print(f"Input: {prices}")
    print(f"Output: {result}, Expected: {expected}")
    print("PASS" if result == expected else "FAIL")
    print("-" * 35)