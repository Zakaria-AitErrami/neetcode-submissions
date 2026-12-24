class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            l = len(s)
            res+= str(l) + "#" + s
        return res


    def decode(self, s: str) -> List[str]:
        res = list()

        i = 0
        while i < len(s):
            j = i
            while s[j]!='#':
                j+=1
            length = int(s[i:j])
            i = j
            word = s[i+1:i+length+1]
            res.append(word)
            # move i
            i+=length+1
        return res
