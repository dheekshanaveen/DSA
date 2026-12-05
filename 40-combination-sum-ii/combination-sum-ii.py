from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        
        def backtrack(start: int, path: List[int], remaining: int):
            if remaining == 0:
                res.append(path[:])
                return
                
            for i in range(start, len(candidates)):
                # Skip duplicate elements at the same recursion depth
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                if candidates[i] > remaining:
                    break
                    
                path.append(candidates[i])
                backtrack(i + 1, path, remaining - candidates[i])  # i + 1: each element used once
                path.pop()
                
        backtrack(0, [], target)
        return res