class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        
        # we are going to make doubly adjacent list
        pairs_dict = defaultdict(list)
        for a,b in pairs:
            pairs_dict[a].append(b)
            pairs_dict[b].append(a)
        
        seen = set()

        def dfs(index):
            # our goal is to find out which indexes re connected directly and indirectly
            if index in seen:
                return
            group.append(index)
            seen.add(index)
            for j in pairs_dict[index]:
                dfs(j)
        result = [""] * len(s)
        for i in range(len(s)):
            if i not in seen:
                group = []
                dfs(i)
            
                char = [s[i] for i in group]
                group.sort()
                char.sort()
                
                for idx, ch in zip(group, char):
                    result[idx] = ch
            
        return "".join(result)

