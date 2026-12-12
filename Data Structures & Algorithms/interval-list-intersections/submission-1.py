class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        i, j = 0, 0 
        res = []
        while i < len(firstList) and j < len(secondList):
            x1, y1 = firstList[i][0], firstList[i][1]
            x2, y2 = secondList[j][0], secondList[j][1]

            l = max(x1, x2)
            r = min(y1, y2)

            if x2 <= y1 and y2 >= x1:
                res.append([l, r])

            if y1 == y2:
                i+=1
                j+=1

            if y1 < y2:
                i+=1
                
            if y1 > y2: 
                j+=1 

        return res
    

# 1 _______ 5
#      2 _____6


#          7______9      10_____15
# 2 _________8 8__________12

# _____ _____ ____ ____
# _____________________

# _____________
# __ __ ___

# Intersection
# 1) x == x' and y == y'
#     (x, y)
# 2) x > x' and x < y'
#     (x, y')
# 3) y > x' and y < y'
#     (x', y)

# Non intersection
# 1) x < x' and y < y'
# 2) x > x' and y > y'