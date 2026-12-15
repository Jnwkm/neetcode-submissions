class Solution:
    def isPalindrome(self, s: str) -> bool:
        filteredStr = "".join(ch.lower() for ch in s if ch.isalnum())
        if len(filteredStr) <= 1:
            return True

        startIndex = 0
        endIndex = len(filteredStr) - 1
        isPalindrome = False
        while startIndex < endIndex:
            isPalindrome = (filteredStr[startIndex] == filteredStr[endIndex])
            startIndex += 1
            endIndex -= 1
        return isPalindrome