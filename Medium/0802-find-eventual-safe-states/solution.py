class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
   
        g={i:[] for i in range(len(graph))}
        d={i:0 for i in range(len(graph))}
        for i in range(len(graph)):
            for j in graph[i]:
                g[j].append(i)
                d[j]+=1
        def topologicalsort(g):
            d={}
            # d={u:0 for u in graph}
            #indegree
            for u in g:
                d[u]=0
            for u in g:
                for v in g[u]: # 2,4
                    d[v]+=1
            q=[]
            ans=[]
            for i in d:
                if d[i]==0:
                    q.append(i)
            while q:   #q=[1]
                data=q.pop(0)  
                ans.append(data)  #[0]
                for i in g[data]:
                    d[i]-=1  #{0:0 1:0 2:1 3:2 4:0}
                    if d[i]==0:
                        q.append(i)
            return sorted(ans)
                    
        return topologicalsort(g)

      
