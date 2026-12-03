class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mams= set()
        for i in nums:
            if i in mams:
                return True

            mams.add(i)
        return False

       
