class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        def bfs(start,graph):
            q=[]
            v=[]
            q.append(start)
            v.append(start)
            while q:
                data=q.pop(0)
                for i in graph[data]:
                    if i not in v:
                        v.append(i)
                        q.append(i)
            return True if len(v)==len(rooms) else False
        graph={}
        for i in range(len(rooms)):
            graph[i]=rooms[i]
        print(graph)
        return True if bfs(0,graph)==True else False
         
        
    
