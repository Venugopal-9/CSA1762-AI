from collections import deque

goal = ((1,2,3),(4,5,6),(7,8,0))

def get_moves(state):
    moves = []
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                x, y = i, j
    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    for dx, dy in directions:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new = [list(row) for row in state]
            new[x][y], new[nx][ny] = new[nx][ny], new[x][y]
            moves.append(tuple(map(tuple, new)))
    return moves

def bfs(start):
    q = deque([(start, [])])
    visited = set()
    while q:
        state, path = q.popleft()
        if state == goal:
            return path + [state]
        visited.add(state)
        for move in get_moves(state):
            if move not in visited:
                q.append((move, path + [state]))

start = ((1,2,3),(4,0,6),(7,5,8))
solution = bfs(start)

for step in solution:
    for row in step:
        print(row)
    print()
