class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        lookup = {ele : i for i, ele in enumerate(nums)}

        for a, b in operations:
            if a in lookup:
                idx = lookup[a]
                nums[idx] = b
                
                del lookup[a]
                lookup[b] = idx

        return nums


        