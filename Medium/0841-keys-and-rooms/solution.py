class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        q = [0]
        visited = {0}
        l=[]
        while q:
            room = q.pop(0)
            l.append(room)
            for key in rooms[room]:
                if key not in visited:
                    visited.add(key)
                    q.append(key)
        if len(l)==len(rooms):
            return True
        else:
            return False
