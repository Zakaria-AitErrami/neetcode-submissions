class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapDict = defaultdict(list)

        for s in strs:
            mapDict[''.join(sorted(s))].append(s)
        
        return list(mapDict.values())
