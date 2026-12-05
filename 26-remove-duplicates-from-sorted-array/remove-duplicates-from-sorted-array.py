from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1  # Position to place the next unique element
        
        for i in range(1, len(nums)):
            # If the current number is different from the previous one, it's unique
            if nums[i] != nums[i - 1]:
                nums[k] = nums[i]
                k += 1
                
        return k