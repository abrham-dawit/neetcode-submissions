class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup_nums = set()

        for n in nums:
            if n in dup_nums:
                return True
            
            dup_nums.add(n)
        return False