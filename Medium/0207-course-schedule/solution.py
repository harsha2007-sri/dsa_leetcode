class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        g={i:[] for i in range(numCourses)}
        d={i:0 for i in range(numCourses)}
        for i in prerequisites:
            d[i[1]]+=1
            g[i[0]].append(i[1])
            g[i[1]].append(i[0])
        q=[]
        ans=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        if len(q)<=0:
            return False
        while q:
            data=q.pop(0)
            ans.append(data)
            for i in g[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        return len(ans)==numCourses
