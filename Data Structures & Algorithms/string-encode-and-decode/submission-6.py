class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        j = 0
        res = []
        while j < len(s):
            if s[i] == '#':
                print("idx j" + str(j) + " idx i " + str(i))
                print(s[j:i])
                s_len = int(s[j:i])
                res.append(s[i+1 : 1 + i + s_len])
                j = s_len + i + 1
                i = s_len + i + 1
            else:
                i += 1
        return res