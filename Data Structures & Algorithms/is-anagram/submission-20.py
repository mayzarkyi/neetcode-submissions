class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        count = [0] * 26

        if len(s) != len(t):
            return False

        for char in range(len(s)): 
            count[ord(s[char]) - ord('a')] += 1
            count[ord(t[char]) - ord('a')] -=1

        for letter in range(len(count)): 
            if count[letter] != 0: 
                return False
        
        return True
        

        