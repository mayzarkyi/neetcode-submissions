class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, combo, cur_sum):
            if i >= len(nums) or cur_sum > target:
                return
            if cur_sum == target:
                res.append(combo.copy())
                return


            # reuse cur num
            combo.append(nums[i])
            dfs(i, combo, cur_sum + nums[i])
            combo.pop()

            # move to next num
            dfs(i + 1, combo, cur_sum)


        dfs(0, [], 0)
        return res



        

        
        