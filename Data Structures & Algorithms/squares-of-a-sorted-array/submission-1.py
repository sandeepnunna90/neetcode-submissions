class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l, r = 0, len(nums)-1
        result = []

        while l <= r:
            lS = nums[l]**2
            rS = nums[r]**2
            if lS > rS:
                result.append(lS)
                l += 1
            else:
                result.append(rS)
                r -= 1

        return result[::-1]