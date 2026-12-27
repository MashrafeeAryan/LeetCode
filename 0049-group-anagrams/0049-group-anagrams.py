class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        anagrams:
        1. loop through them
        2. index array lists 
        4. convert tuple and put in a dict
        5. if a new word has the same key or smae index list i will append it
        6. 
        """

        anagrams = defaultdict(list)

        for word in strs:
            key = [0] * 26
            for char in word:
                index = ord(char) - ord("a")
                key[index]+=1
            
            anagrams[tuple(key)].append(word)
        
        return [word for word in anagrams.values()]