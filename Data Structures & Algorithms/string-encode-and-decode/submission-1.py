class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        cur_l = ""
        i = 0
        res = []

        while i < len(s):
            if s[i] == "#":
                length = int(cur_l)
                res.append(s[i + 1:i + 1 + length])
                i += length + 1
                cur_l = ""
            else:
                cur_l += s[i]
                i += 1

        return res