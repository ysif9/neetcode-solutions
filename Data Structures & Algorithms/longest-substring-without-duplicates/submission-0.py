class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # variable length window 
        l=0
        longest=0
        sett=set()
        n=len(s)

        for r in range(n):
            while s[r] in sett:
                sett.remove(s[l])
                l+=1
            sett.add(s[r])
            curr_length=r-l+1
            longest=max(curr_length,longest)
        return longest