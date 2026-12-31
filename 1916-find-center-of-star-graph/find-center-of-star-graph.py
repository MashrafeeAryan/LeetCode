class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        """
        U: 
        P:
        dict:
        key: the node: value a list of all of adjacent nodes
        idea: the among the values the one that has highest adjancent is the center node

        """
        seen = defaultdict(list)
        for node1, node2 in edges:
            seen[node1].append(node2)
            seen[node2].append(node1)
        max_len = 0
        center_node = None
        for node, value in seen.items():
            if len(value) > max_len:
                center_node = node
                max_len = len(value)
        
        return center_node