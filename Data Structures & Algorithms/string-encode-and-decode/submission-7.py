class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        s_len = 0
        res = []

        while i < len(s):
            if s[i] == "#":
                res.append(s[i + 1 : i + 1 + s_len])
                i = i + 1 + s_len
                s_len = 0
            else:
                s_len = s_len * 10 + int(s[i])
                i += 1

        return res