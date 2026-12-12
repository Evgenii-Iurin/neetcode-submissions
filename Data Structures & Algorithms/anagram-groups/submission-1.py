from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

            res = []    
            r = defaultdict(list)

            for i in range(len(strs)):
                mask = [0] * 26
                for l in strs[i]:
                    mask[ord(l) - ord('a')] += 1
                r[tuple(mask)].append(i)

            for key in r.keys():
                res.append([strs[el] for el in r[key]])

            return res

            
            # 1) dict[mask] = index
            #     1.1) if it's already here --> dict[mask].append(index)

            # 2) create result array 
