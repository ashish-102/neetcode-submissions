class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hsnum = set(nums)
        ml = 0
        
        for i in range(len(nums)):
            if nums[i] - 1 not in hsnum:
                length = 1
                curr = nums[i]

                while curr+1 in hsnum:
                    curr += 1
                    length += 1
            
                ml = max(ml, length)

        return ml
