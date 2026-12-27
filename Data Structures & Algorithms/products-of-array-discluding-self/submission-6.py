class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1] *len(nums)
        post = [1] *len(nums)

        for i, n in enumerate(nums):
            if i - 1 < 0:
                pref[i] = n
            else:
                pref[i] = pref[i-1]*n

        for i in range(len(nums)-1, -1, -1):
            if i==len(nums)-1:
                post[i] = nums[i]
            else:
                post[i] = post[i+1] * nums[i]
        
        output = [1] * len(nums)

        for i in range(len(nums)):
            # output[i] = prefix[i-1] * postfix[i+1]
            if i - 1 < 0:
                pre = 1
            else:
                pre = pref[i-1]
            if i +1 >= len(nums):
                postf = 1
            else:
                postf = post[i+1]
            output[i] = pre * postf
        return output