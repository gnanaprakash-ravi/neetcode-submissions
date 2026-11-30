class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pocket = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in pocket:
                return [pocket[diff], i]
            
            pocket[nums[i]] = i
        