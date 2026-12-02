class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = re.sub(r'[^a-zA-Z0-9]', '', s)
        text = text.lower()

        left = 0
        right = len(text)-1
        while left <= right:
            if text[left] == text[right]:
                left+=1
                right-=1
            else:
                return False
        return True
        