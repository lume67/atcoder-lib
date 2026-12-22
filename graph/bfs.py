# https://github.com/lume67/atcoder-lib/blob/main/graph/bfs.py
from collections import deque
def bfs(grid,sy,sx):
    inf = -1
    r = len(grid)
    c = len(grid[0])
    q = deque([(sy,sx)])#スタート地点をキューに入れる
    dist =[[inf]*c for _ in range(r)]
    dist[sy][sx]=0

    move = [(1,0),(0,1),(-1,0),(0,-1)]#移動方向を定義
    while len(q) != 0:
        cy,cx = q.popleft()

        for dy,dx in move:
            ny = cy+dy
            nx = cx+dx

            if not(0 <= ny < r and 0 <= nx < c):
                continue

        #ここに条件書く

            if grid[ny][nx] =='#':#例えばこんな感じ
                continue

            if dist[ny][nx] == inf:
                dist[ny][nx] = dist[cy][cx] + 1
                q.append((ny,nx))
    return dist
