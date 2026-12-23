class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 3 -> 0 calculate the needed number to sum to the taget (i need 4)
        # 4 -> 1

        numIndex = dict()
        #for i,n in enumerate(nums):
        #    numIndex[n] = i
        
        for i, num in enumerate(nums):
            needed = target - num
            if needed in numIndex:
                return [numIndex[needed], i]
            else:
                numIndex[num] = i

