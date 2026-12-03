class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) < 2:
            return True

        text = ""

        for char in s:
            if char.isalnum():
                text += char.lower()

        i, j = 0, len(text) - 1

        while i < j:
            if text[i] != text[j]:
                return False
            i += 1
            j -= 1

        return True
            