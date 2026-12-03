class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        lettersmap = {2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 
               7: 'pqrs', 8: 'tuv', 9: 'wxyz'}
        res = []
        temp = []

        if not len(digits): 
            return res
        
        def dfs(i): 
            if i == len(digits): 
                res.append("".join(temp))
                return 

            num = int(digits[i])
            chars = lettersmap[num]

            for char in chars: 
                temp.append(char)
                dfs(i+1)
                temp.pop()
                
            
        dfs(0)
        return res




    
        
