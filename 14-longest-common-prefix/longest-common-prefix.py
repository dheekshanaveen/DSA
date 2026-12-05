from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        for i in range(len(strs[0])):
            char = strs[0][i]
            for s in strs[1:]:
                # Stop if we hit the end of a shorter string or find a mismatch
                if i == len(s) or s[i] != char:
                    return strs[0][:i]
                    
        return strs[0]