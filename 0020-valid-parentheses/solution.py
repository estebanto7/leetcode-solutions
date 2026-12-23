class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        for i in range(len(s)):
            if stack != []:
                if (stack[-1], s[i]) in {("(",")"), ('[',']'), ('{','}')}:
                    stack.pop()
                else:
                    stack.append(s[i])
            else:
                stack.append(s[i])
        return True if stack == [] else False
