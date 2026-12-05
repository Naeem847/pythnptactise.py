# task 2 Variables and data types:
name="Ai student"
age=22
marks=[85,90,78]
student={"name":name,"age":age,"marks":marks}
print(student)
# task 3 control structure:
for i in range(1,6):
    if i%2==0:
        print(i,"is even")
    else:
        print(i,"is odd")
#task 4 functions:


def isMatch(s: str, p: str) -> bool:
    m, n = len(s), len(p)

    dp = [[False] * (n + 1) for _ in range(m + 1)]

    # Empty string matches empty pattern
    dp[0][0] = True

    # Handle patterns like a*, a*b*, a*b*c*
    for j in range(2, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]

    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):

            if p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]

            elif p[j - 1] == '*':
                # Zero occurrence
                dp[i][j] = dp[i][j - 2]

                # One or more occurrences
                if p[j - 2] == '.' or p[j - 2] == s[i - 1]:
                    dp[i][j] = dp[i][j] or dp[i - 1][j]

    return dp[m][n]


# Test cases
print(isMatch("aa", "a"))       
print(isMatch("aa", "a*"))      
print(isMatch("ab", ".*"))     
print(isMatch("aab", "c*a*b"))  
print(isMatch("mississippi", "mis*is*p*."))  

# tasks 2
def lengthOfLongestSubstring(s: str) -> int:
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):

        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        char_set.add(s[right])

        max_length = max(max_length, right - left + 1)

    return max_length


print(lengthOfLongestSubstring("abcabcbb"))  
print(lengthOfLongestSubstring("bbbbb"))     
print(lengthOfLongestSubstring("pwwkew"))    

# leetcode practice question longestConsecutive from leetcode
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        longest=0
        for x in s:
            if x-1 not in s:
                length=1
                while x + length in s:
                    length +=1

                longest=max(longest,length)  
        
        return longest        

sol = Solution()
print(sol.longestConsecutive([100, 4, 200, 1, 3, 2]))              
# leetcode practice question longestConsecutive from leetcode
class Solution:
    def sumOfThree(self, num: int) -> list[int]:
        if num % 3 !=0:
            return []
        x_mid= num // 3
        return [x_mid-1,x_mid,x_mid+1]