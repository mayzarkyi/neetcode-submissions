class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        lettersmap = {2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 
               7: 'pqrs', 8: 'tuv', 9: 'wxyz'}
        res = []
        cur_combo = []

        if not len(digits): 
            return res
        
        def dfs(i): 
            if i == len(digits): 
                res.append("".join(cur_combo))
                return 

            num = int(digits[i])
            chars = lettersmap[num]

            for char in chars: 
                cur_combo.append(char)
                dfs(i+1)
                cur_combo.pop()
                
            
        dfs(0)
        return res




    
        
