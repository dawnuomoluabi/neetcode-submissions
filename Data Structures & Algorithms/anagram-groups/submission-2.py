class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for each string, create a count of its letters 
        # use that count as the key to our hashmap. Append the orignal string to the list at key = counter
        # counter could be a list -> convert to a tuple to use as the key
        groups = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for char in s:
                count[ord(char) - ord('a')] += 1
            groups[tuple(count)].append(s)
        return list(groups.values())