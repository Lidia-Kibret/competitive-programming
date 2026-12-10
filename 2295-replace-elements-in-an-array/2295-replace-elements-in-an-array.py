class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        positions = {}

        for i in range(len(nums)):
            positions[nums[i]] = i

        for old, new in operations:
            index = positions[old]

            nums[index] = new

            positions.pop(old)
            positions[new] = index

        return nums
