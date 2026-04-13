class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1 = {}
        map2 = {}
        if len(s)!=len(t):
            return False
        for x,y in zip(s,t):
            map1[x] = map1.get(x,0)+1
            map2[y] = map2.get(y,0)+1
        if map1==map2:
            return True
        print(map1,map2)
        return False
        