class Solution:
    def isValid(self, s: str) -> bool:
        # if len(s) % 2 != 0:
        #     return False
        bracket_stack = []
        brackets = {")": "(", "}": "{", "]": "["}
        
        for b in s:
            if b not in brackets: # if b is not a closing bracket
                bracket_stack.append(b)
            elif not bracket_stack or bracket_stack[-1] != brackets[b]:
                return False
            else: 
                bracket_stack.pop()

        return not bracket_stack

        