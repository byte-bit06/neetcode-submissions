class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        def arr(string):
            results = [0] * 26

            for i in string:
                results[ord(i.upper()) - 65 ] += 1
            return results

        if arr(s) == arr(t):
            return True
        else:
            return False