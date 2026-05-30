# 5. Longest Palindromic Substring'

def longestPalindrome(s: str) -> str:
    ans = ""
    for i in range(len(s)):
        res = expandPalindrome(s, i, i)
        if len(ans) < len(res):
            ans = res
        res = expandPalindrome(s, i, i + 1)
        if len(ans) < len(res):
            ans = res
    return ans

def expandPalindrome(s: str, idx: int, jdx: int):
    while idx >= 0 and jdx < len(s) and s[idx] == s[jdx]:
        idx -= 1
        jdx += 1
    return s[idx + 1:jdx]

print(longestPalindrome("abaaba"))
