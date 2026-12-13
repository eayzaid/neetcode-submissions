class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(s) : 
            start , end = 0 , len(s) - 1
            while start < end : 
                if s[start] != s[end] : 
                    return False
                start += 1
                end -= 1
            return True
        i , j = 0 , len(s) - 1
        while i < j : 
            if s[i] != s[j] :
                return isPalindrome(s[i+1:j+1]) or isPalindrome(s[i:j])
            i += 1 
            j -= 1
        return True