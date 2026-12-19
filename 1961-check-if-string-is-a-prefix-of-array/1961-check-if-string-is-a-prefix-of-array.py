class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        curr=""
        for i in range(len(words)):
            curr += words[i]
            if curr in s:
                if curr ==s:
                    return True
        return False 