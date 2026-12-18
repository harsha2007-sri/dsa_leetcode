class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        indegree=[0]*n
        for _,v in edges:
            indegree[v]+=1                               
        l=[]
        for i in range(n):
            if indegree[i]==0:
                l.append(i)
        return l
