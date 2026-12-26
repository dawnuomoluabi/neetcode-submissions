class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = [str(sorted(s)) for s in strs]
        an_grps = {}
        # Initialize buckets
        for g in groups:
            if g not in an_grps:
                an_grps[g] = []
        for s in strs:
            sorted_s = str(sorted(s))
            an_grps[sorted_s].append(s)
        
        return list(an_grps.values())