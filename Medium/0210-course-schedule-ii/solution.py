class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        d={i:0 for i in range(numCourses)}
        graph={i:[] for i in range(numCourses)}
        for u in prerequisites:
            d[u[1]]+=1
            graph[u[0]].append(u[1])
        q=[]
        ans=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        while q:
            data=q.pop(0)
            ans.insert(0,data)
            for i in graph[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        return ans if len(ans)==numCourses else []
