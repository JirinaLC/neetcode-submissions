class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        singles = list()
        for n in nums:
            if n in singles:
                return True
               
            singles.append(n)
        return False