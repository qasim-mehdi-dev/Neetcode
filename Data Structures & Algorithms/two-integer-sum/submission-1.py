class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        HashMap = {}
        
        for i in range(len(nums)):
            difference = target - nums[i]

            if difference in HashMap:
                return [HashMap[difference], i]
            HashMap[nums[i]] = i
           
        return False