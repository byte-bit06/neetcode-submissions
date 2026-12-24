class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def arr(string):
            results = [0] * 26

            for i in string:
                results[ord(i.upper()) - 65] += 1 

            return results

        dict = {}

        for j in strs:
            if str(arr(j)) in dict:
                dict[str(arr(j))].append(j)
            else:
                dict[str(arr(j))] = [j]
        
        groups = []
        for k in dict:
            groups.append(dict[k])

        return groups
            