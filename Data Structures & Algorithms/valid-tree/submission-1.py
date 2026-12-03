class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """

        """
        if len(edges) != n - 1:
            return False # check for cycles

        adjList = defaultdict(list) # node: neighbor

        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        visit = set()
        queue = deque([0]) #node, parent

        visit.add(0)

        while queue:
            node = queue.popleft()

            for nei in adjList[node]:
                # if nei == parent: # skip where we can come
                #     continue
                if nei in visit:
                    continue #skip parents
                visit.add(nei)
                queue.append(nei)
        return len(visit) == n

        