class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        degree={i:[0,0] for i in range(1,n+1)}
        for u,v in trust:
            degree[v][0]+=1
            degree[u][1]+=1
        for i in degree:
            if degree[i][1]==0 and degree[i][0]==n-1:
                return i
        return -1
