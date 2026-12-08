class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:

        n = len(nums)
        total_sum = sum(nums)

        left_sum = 0
        min_diff = float('inf')
        ans = 0

        for i in range(n):

            left_sum += nums[i]

            left_avg = left_sum // (i + 1)

            right_count = n - i - 1
            right_sum = total_sum - left_sum

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = right_sum // right_count

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                ans = i

        return ans
