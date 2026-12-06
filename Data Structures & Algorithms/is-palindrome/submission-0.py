class Solution:
    def isPalindrome(self, s: str) -> bool:
        sw = ''
        for i in s:
            if i.isalnum():
                sw += i.lower()
        print(sw)
        left = 0
        right = len(sw)-1

        while left <= right:
            if sw[left].lower() == sw[right].lower():
                left += 1
                right -= 1
            else:
                return False
        return True