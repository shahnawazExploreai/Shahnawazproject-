
# Maze Solver AI - A* search
import heapq, random

def generate_maze(rows=11, cols=21, seed=4):
    rng = random.Random(seed)
    maze = [['#']*cols for _ in range(rows)]
    stack = [(1, 1)]; maze[1][1] = ' '
    while stack:
        r, c = stack[-1]
        neighbours = [(r+dr, c+dc) for dr, dc in [(0,2),(0,-2),(2,0),(-2,0)]
                      if 0 < r+dr < rows-1 and 0 < c+dc < cols-1 and maze[r+dr][c+dc] == '#']
        if not neighbours:
            stack.pop(); continue
        nr, nc = rng.choice(neighbours)
        maze[(r+nr)//2][(c+nc)//2] = ' '
        maze[nr][nc] = ' '
        stack.append((nr, nc))
    return maze

def solve(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    open_heap = [(0, start)]
    came, cost = {start: None}, {start: 0}
    while open_heap:
        _, cur = heapq.heappop(open_heap)
        if cur == goal:
            break
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nxt = (cur[0]+dr, cur[1]+dc)
            if 0 <= nxt[0] < rows and 0 <= nxt[1] < cols and maze[nxt[0]][nxt[1]] != '#':
                new_cost = cost[cur] + 1
                if nxt not in cost or new_cost < cost[nxt]:
                    cost[nxt] = new_cost
                    priority = new_cost + abs(nxt[0]-goal[0]) + abs(nxt[1]-goal[1])
                    heapq.heappush(open_heap, (priority, nxt))
                    came[nxt] = cur
    if goal not in came:
        return []
    path, cur = [], goal
    while cur:
        path.append(cur); cur = came[cur]
    return path[::-1]

def demo():
    maze = generate_maze()
    start, goal = (1, 1), (9, 19)
    path = solve(maze, start, goal)
    for r, c in path:
        maze[r][c] = '.'
    maze[start[0]][start[1]] = 'S'; maze[goal[0]][goal[1]] = 'G'
    lines = ['Maze Solver AI (A* search, . = rasta):']
    lines += [''.join(row) for row in maze]
    lines.append(f'Sabse chhota rasta: {len(path)} steps')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
