class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        hashmap_two = {}
        for char in s:
            hashmap[char] = s.count(char)
        for char in t:
            hashmap_two[char] = t.count(char)
        return hashmap == hashmap_two