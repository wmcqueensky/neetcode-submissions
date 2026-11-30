class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product, zeroCount = 1, 0
        for num in nums:
            if num:
                product *= num
            else:
                zeroCount += 1

        if zeroCount > 1:
            return [0] * len(nums)

        result = [0] * len(nums)

        for i, num in enumerate(nums):
            if zeroCount > 0:
                if num:
                    result[i] = 0
                else:
                    result[i] = product
            else:
                result[i] = product // num
        return result

