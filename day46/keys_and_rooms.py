class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        def dfs(i):
            for key in rooms[i]:
                if key not in visited:
                    visited.add(key)
                    dfs(key)
        visited = {0}
        dfs(0)
        return len(visited)==len(rooms)