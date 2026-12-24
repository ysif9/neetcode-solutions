class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq_window=Counter()
        freq_s1=Counter(s1)
        r=len(s1)-1
        l=0
        freq_window=Counter(s2[l:r+1])

        while r<len(s2):
            if freq_window==freq_s1:
                return True
            freq_window[s2[l]]-=1
            l+=1
            r+=1
            if r < len(s2):
                freq_window[s2[r]] += 1
        return False
            

        
        

        