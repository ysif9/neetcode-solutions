class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            letters = [0]*26
            for char in word:
                letters[ord(char)-ord("a")]+=1
            word_org = tuple(letters)
            if word_org not in groups.keys():
                groups[word_org] = []
                groups[word_org].append(word)
            else:
                groups[word_org].append(word)
            

        return list(groups.values())

