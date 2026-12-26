class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {str(Counter(sorted(x))) : [] for x in strs} # counter group : [strings]
        for s in strs:
            count = str(Counter(sorted(s)))
            groups[count].append(s)

        return list(groups.values())