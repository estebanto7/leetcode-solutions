import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        clean = re.sub(r'[^a-zA-Z0-9]','',s).lower()

        if len(clean) == 0:
            return True
        for i in range(len(clean)):
            l, r = clean[i], clean[-(i+1)]
            if l != r:
                return False

        return True
