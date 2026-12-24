class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}

        for i in range(len(nums)):
            looking = target - nums[i]

            if looking in dict:
                return [dict[looking], i]
            else:
                dict[nums[i]] = i
        