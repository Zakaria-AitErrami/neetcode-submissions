class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        pref, postf, output = [1] * length, [1] * length, [1] * length

        for i in range(1, len(nums)):
            pref[i]=pref[i-1]*nums[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            postf[i]=nums[i+1]*postf[i+1]
        
        for i in range(length):
            output[i] = pref[i] * postf[i]
        return output
            
