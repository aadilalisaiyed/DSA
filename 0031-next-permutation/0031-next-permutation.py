class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if nums == sorted(nums,reverse = True): 
            nums.sort()
            return nums
        s=n-1
        f=n-2
        while(f>=0 and nums[f]>=nums[f+1]):
            f-=1
        while(nums[s]<=nums[f]):
            s-=1
        nums[f],nums[s]=nums[s],nums[f]
        f+=1
        s = n-1
        while f<s:
            nums[f],nums[s]=nums[s],nums[f]
            f+=1
            s-=1

        
        