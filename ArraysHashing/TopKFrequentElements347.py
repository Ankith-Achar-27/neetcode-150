class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        ans = []
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for i in range(k):
            max_key = max(freq,key=freq.get)
            ans.append(max_key)
            del freq[max_key]

        return ans



solution = Solution()
print(f"Test case 1: {solution.topKFrequent([1,1,1,2,2,3],2)}")
print(f"Test case 2: {solution.topKFrequent([1],1)}")
print(f"Test case 3: {solution.topKFrequent([1,2,1,2,1,2,3,1,3,2],2)}")