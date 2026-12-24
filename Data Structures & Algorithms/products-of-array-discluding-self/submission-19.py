class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        leftToRight = []
        rightToLeft = [0] * len(nums)
        past = 1
        past2 = 1
        product = 1
        product2 = 1
        results = []

        for i in nums:
            leftToRight.append(product*past)
            product *= past
            past = i
        

        for j in range(len(nums) - 1, -1, -1):
            rightToLeft[j] = past2 * product2
            product2 *= past2
            past2 = nums[j]

        for k in range(len(nums)):
            results.append(leftToRight[k] * rightToLeft[k])

        return results
