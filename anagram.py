def isAnagram(s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
s = 'racecar'
t = 'carrace'
res = isAnagram(s,t)
print(res)
