class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        degree={}
        for i,j in paths:
            degree[i]=[0,0]
            degree[j]=[0,0]
        for u,v in paths:
            degree[v][0]+=1
            degree[u][1]+=1
        for i in degree:
            if degree[i][1]==0:
                return i
