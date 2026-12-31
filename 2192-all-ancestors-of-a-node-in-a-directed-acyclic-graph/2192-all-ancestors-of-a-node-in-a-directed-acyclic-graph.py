class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:

        from collections import defaultdict

        # Reverse adjacency list: destination -> parents
        adj = defaultdict(list)

        for source, destination in edges:
            adj[destination].append(source)

        answer = []

        for i in range(n):
            visited = set()
            ancestors = []

            def dfs(node):
                for parent in adj[node]:
                    if parent in visited:
                        continue

                    visited.add(parent)
                    ancestors.append(parent)
                    dfs(parent)

            dfs(i)
            answer.append(sorted(ancestors))

        return answer