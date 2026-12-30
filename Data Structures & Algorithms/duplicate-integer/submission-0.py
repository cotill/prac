class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        lsit = []
        for i in nums:
            if i not in lsit:
                lsit.append(i)
            else:
                return True
        
        return False
        