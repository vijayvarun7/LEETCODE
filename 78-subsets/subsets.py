class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result=[]
        def gen(current,index):
            if index==len(nums):
                result.append(current.copy())
                return
            current.append(nums[index])
            gen(current,index+1)
            current.pop()
            gen(current,index+1)
        gen([],0)
        return result