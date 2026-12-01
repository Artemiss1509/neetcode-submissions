class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        left = 0
        for i in s:
            if (i - 1) not in s:
                leng = 1
                while (i+leng) in s:
                    leng+=1
                left = max(left, leng)
        return left