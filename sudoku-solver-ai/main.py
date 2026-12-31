
# Sudoku Solver AI - backtracking with MRV heuristic
PUZZLE = [
    [5,3,0,0,7,0,0,0,0],[6,0,0,1,9,5,0,0,0],[0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],[4,0,0,8,0,3,0,0,1],[7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],[0,0,0,4,1,9,0,0,5],[0,0,0,0,8,0,0,7,9],
]

def candidates(grid, r, c):
    used = set(grid[r]) | {grid[i][c] for i in range(9)}
    br, bc = r//3*3, c//3*3
    used |= {grid[i][j] for i in range(br, br+3) for j in range(bc, bc+3)}
    return [n for n in range(1, 10) if n not in used]

def solve(grid):
    grid = [row[:] for row in grid]
    empty = [(r, c) for r in range(9) for c in range(9) if grid[r][c] == 0]
    if not empty:
        return grid
    # MRV: sabse kam candidates wala cell pehle
    r, c = min(empty, key=lambda rc: len(candidates(grid, *rc)))
    for n in candidates(grid, r, c):
        grid[r][c] = n
        result = solve(grid)
        if result:
            return result
    return None

def show(grid):
    lines = []
    for i, row in enumerate(grid):
        if i and i % 3 == 0:
            lines.append('------+-------+------')
        lines.append(' | '.join(' '.join(str(x) for x in row[j:j+3]) for j in (0, 3, 6)))
    return lines

def demo():
    solved = solve(PUZZLE)
    lines = ['Sudoku Solver AI:', 'Puzzle:'] + show(PUZZLE) + ['Solved:'] + show(solved)
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
