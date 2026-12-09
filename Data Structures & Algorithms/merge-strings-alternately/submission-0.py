class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        j = 0
        word3 = ''
        while i < len(word1) and j < len(word2):
            word3 += word1[i]
            word3 += word2[j]

            i += 1
            j += 1
        

        if i < len(word1):
            # append rest of word1
            word3 += word1[i:]
        elif j < len(word2):
            # append rest of word2
            word3 += word2[j:]

        return word3