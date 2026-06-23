import heapq

# ---------- Union Find for Kruskal ----------
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)

        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx

        self.parent[ry] = rx

        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        return True


# ---------- Kruskal's Algorithm ----------
def kruskal(n, edges):
    edges.sort()

    uf = UnionFind(n)
    mst = []
    total_cost = 0

    for w, u, v in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
            total_cost += w

            if len(mst) == n - 1:
                break

    return mst, total_cost


# ---------- Prim's Algorithm ----------
def prim(n, adj, start=0):
    visited = [False] * n
    pq = [(0, start, -1)]

    mst = []
    total_cost = 0

    while pq:
        weight, u, parent = heapq.heappop(pq)

        if visited[u]:
            continue

        visited[u] = True

        if parent != -1:
            mst.append((parent, u, weight))
            total_cost += weight

        for v, w in adj[u]:
            if not visited[v]:
                heapq.heappush(pq, (w, v, u))

    return mst, total_cost


# ---------- Graph ----------
n = 7

edges = [
    (7, 0, 1),
    (5, 0, 3),
    (8, 1, 2),
    (9, 1, 3),
    (7, 1, 4),
    (5, 2, 4),
    (15, 3, 4),
    (6, 3, 5),
    (8, 4, 5),
    (9, 4, 6),
    (11, 5, 6)
]

adj = {i: [] for i in range(n)}

for w, u, v in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

# ---------- Run Algorithms ----------
k_mst, k_cost = kruskal(n, edges[:])
p_mst, p_cost = prim(n, adj)

# ---------- Output ----------
print("=== Kruskal's MST ===")
for u, v, w in k_mst:
    print(f"    Edge ({u} - {v})  Weight: {w}")
print(f"    Total MST Cost: {k_cost}")

print("\n=== Prim's MST ===")
for u, v, w in p_mst:
    print(f"    Edge ({u} - {v})  Weight: {w}")
print(f"    Total MST Cost: {p_cost}")