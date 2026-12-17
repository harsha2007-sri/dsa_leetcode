class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for i in edges[0]:
            if i in edges[1]:
                return i
        """
        degree={}
        for u,v in edges:
            degree[u]=degree.get(u,0)+1
            degree[v]=degree.get(v,0)+1
        for i in degree:
            if degree[i]==len(edges):
                return i"""


    
