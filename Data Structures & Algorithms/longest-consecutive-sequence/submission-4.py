class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numMap = defaultdict(int)
        result = 0

        for num in nums:
            if not numMap[num]:
                numMap[num] = numMap[num - 1] + numMap[num + 1] + 1
                numMap[num - numMap[num - 1]] = numMap[num]
                numMap[num + numMap[num + 1]] = numMap[num]
                result = max(result, numMap[num])
        return result
