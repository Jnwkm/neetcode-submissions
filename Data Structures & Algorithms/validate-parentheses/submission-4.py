class Solution:
    def isValid(self, s: str) -> bool:
        left = ['(', '{', '[']
        right = [')', '}', ']']
        stack = []
        
        for x in s:
            if x in left:
                stack.append(x)
            else:
                if not stack:
                    return False
                
                curr = stack.pop()
                if x != right[left.index(curr)]:
                    return False
        return len(stack) == 0
