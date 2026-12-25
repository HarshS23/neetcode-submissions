class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Sorting so O(nlogn)
        # nums.sort()
        # for i in range(len(nums)):
        #     if nums[i] == nums[i-1]:
        #         return True 
        # return False 

        # this is O(n)
        seen = set()
        for i in nums:
            if i in seen:
                return True
            else:
                seen.add(i)
        return False 
        
