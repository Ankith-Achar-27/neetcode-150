class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # Approach 1:
        # left = [1] * len(nums)
        # right = [1] * len(nums)
        #
        # for i in range(1, len(nums)):
        #     left[i] = left[i-1] * nums[i-1]
        #
        # for i in range(len(nums)-2, -1,-1 ):
        #     right[i] = right[i+1] * nums[i+1]
        #
        # res = []
        # for i in range(len(nums)):
        #     res.append(left[i] * right[i])
        # return res

        # Approach 2:
        left = [1] * len(nums)
        for i in range(1, len(nums)):
            left[i] = left[i - 1] * nums[i - 1]
        product = 1
        for i in range(len(nums) - 2, -1, -1):
            product *= nums[i + 1]
            left[i] = product * left[i]

        return left

obj = Solution()
testcases = [
    [1,2,3,4],
    [-1,1,0,-3,3]
]
for test in testcases:
    print (f"{test} -> {obj.productExceptSelf(test)}")