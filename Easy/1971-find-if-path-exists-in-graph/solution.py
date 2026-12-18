class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:

        queue={i : [] for i in range(n)}
        for u1,v1 in edges:
            queue[u1].append(v1)
            queue[v1].append(u1)
        def bfs(s,dest):
            q=[]
            v=set()
            q.append(s)
            v.add(s)
            while q:
                data=q.pop(0)
                if data == dest:
                    return True
                for i in queue[data]:
                    if i not in v:
                        q.append(i)
                        v.add(i)
        if bfs(source,destination) == True:
            return True
        else:
            return False
