class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # Approach 1 : Though does the work but not optimal
        # nums = sorted(nums)
        # res = []
        # unique = []
        # seen = set()
        # for i in range(len(nums)-2):
        #     j = i+1
        #     k = len(nums)-1
        #     while j < k:
        #         add = nums[i] + nums[j] + nums[k]
        #         if add == 0:
        #             res.append([nums[i], nums[j], nums[k]])
        #             j+=1
        #             k-=1
        #         elif add < 0:
        #             j += 1
        #         else:
        #             k -= 1
        #
        # for num in res:
        #     key = frozenset(num)
        #
        #     if key not in seen:
        #         unique.append(num)
        #         seen.add(key)
        #
        # return unique

        # Approach 2: Optimal
        nums.sort()
        res = []

        for i in range(len(nums) - 2):

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = len(nums) - 1

            while j < k:
                total = nums[i] + nums[j] + nums[k]

                if total == 0:
                    res.append([nums[i], nums[j], nums[k]])

                    j += 1
                    k -= 1
                    #skip duplicate j elements
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1

                    # skip duplicate k elements
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

                elif total < 0:
                    j += 1

                else:
                    k -= 1

        return res



test_cases = [
[-1,0,1,2,-1,-4],
[0,1,1],
[0,0,0]
]
obj = Solution()
answer = list(map(obj.threeSum, test_cases))
print(answer)