from typing import List

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        
        def backtrack(start: int, path: List[int], remaining: int):
            if remaining == 0:
                res.append(path[:])  # Save a copy of the valid combination
                return
                
            for i in range(start, len(candidates)):
                if candidates[i] > remaining:
                    break  # Pruning: no larger candidates can fit
                    
                path.append(candidates[i])
                backtrack(i, path, remaining - candidates[i])  # Pass 'i' to allow reuse
                path.pop()  # Backtrack
                
        backtrack(0, [], target)
        return res