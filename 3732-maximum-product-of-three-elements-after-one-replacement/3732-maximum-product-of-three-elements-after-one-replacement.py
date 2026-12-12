class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        arr = [abs(ele) for ele in nums]
        arr.sort(reverse=True)

        return arr[0] * arr[1] * int(1e5)