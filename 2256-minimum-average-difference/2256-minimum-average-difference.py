class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        psum = list(nums)
        n = len(nums)
        for i in range(1, n):
            psum[i] += psum[i - 1]
        total_sum = sum(nums)
        avg_diff = float('inf')
        ans_idx = -1

        for i in range(len(nums)):
            lavg = psum[i] // (i + 1)
            ravg = 0
            if i != n - 1:
                ravg = (total_sum - psum[i]) // (n - i - 1)

            diff = abs(lavg - ravg)
            if diff < avg_diff:
                avg_diff = diff
                ans_idx = i

        return ans_idx
