class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)-1):
            small=nums[i]
            pos=i
            for j in range(i+1,len(nums)):
                if nums[j]<small:
                    small=nums[j]
                    pos=j
            temp=nums[i]
            nums[i]=small
            nums[pos]=temp