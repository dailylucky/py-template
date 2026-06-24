"""并查集(Union-Find / Disjoint Set Union, DSU)

C++ 对照:
    - 没有 STL 直接对应,常见手写或使用并查集模板
    - 核心思想:维护若干不相交集合,支持合并(union)与查询(find)
    - 路径压缩 + 按秩合并 → 单次操作近似 O(1)(严格意义 O(α(n)))

典型 LeetCode 场景:
    - 连通分量计数(LC 547, 200, 1319)
    - 等式/不等式可满足性(LC 990)
    - 冗余边检测(LC 684, 685)
    - 账户合并 / 字符串等价(LC 721)
    - 带权并查集(LC 399)
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作                | Python(本文件实现)             | C++ 对照                | 复杂度
# --------------------|-------------------------------|-------------------------|--------
# 查找根(含路径压缩)  | uf.find(x)                    | find(x)                 | O(α(n))
# 合并两个集合        | uf.union(x, y)                | union(x, y)             | O(α(n))
# 判断是否同集合      | uf.connected(x, y)            | same(x, y)              | O(α(n))
# 集合数量            | uf.count                      | 无标准对应              | O(1)


# ============================================================
# 二、常用操作代码片段
# ============================================================

class UnionFind:
    """并查集模板:路径压缩 + 按秩合并"""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n              # 秩:树高上界
        self.count = n                   # 当前连通分量数

    def find(self, x: int) -> int:
        """查找 x 的根节点(带路径压缩)"""
        # 迭代写法
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # 路径压缩:把路径上所有节点直接挂到 root
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x: int, y: int) -> bool:
        """合并 x 和 y 所在集合;若已在同一集合返回 False"""
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        # 按秩合并:矮树挂到高树下
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self.count -= 1
        return True

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


# ----- 简化版(只记大小,不记秩) -----
class UnionFindSimple:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # 隔代压缩
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.size[rx] < self.size[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        self.count -= 1
        return True


# ----- 字典版:节点 id 不一定连续(处理字符串、坐标等) -----
class UnionFindMap:
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def add(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


# ----- 递归版 find(简洁但 n 极大时可能爆栈) -----
def find_recursive(uf_parent, x):
    if uf_parent[x] != x:
        uf_parent[x] = find_recursive(uf_parent, uf_parent[x])
    return uf_parent[x]


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:省份数量(LC 547)— 基础并查集
def find_circle_num(is_connected: list[list[int]]) -> int:
    n = len(is_connected)
    uf = UnionFind(n)
    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j] == 1:
                uf.union(i, j)
    return uf.count


# 场景 2:等式方程的可满足性(LC 990)— 先合并等式,再检查不等式
def equations_possible(equations: list[str]) -> bool:
    uf = UnionFind(26)
    for eq in equations:
        if eq[1] == "=":
            uf.union(ord(eq[0]) - ord("a"), ord(eq[3]) - ord("a"))
    for eq in equations:
        if eq[1] == "!" and uf.connected(ord(eq[0]) - ord("a"),
                                          ord(eq[3]) - ord("a")):
            return False
    return True


# 场景 3:冗余连接(LC 684)— 检测成环的最后一条边
def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    uf = UnionFind(len(edges) + 1)            # 节点编号 1..n
    for u, v in edges:
        if not uf.union(u, v):                # 已在同集合 → 这条边成环
            return [u, v]
    return []


# 场景 4:连通网络的操作次数(LC 1319)— n 个节点,需要 count - 1 条边连通
def make_connected(n: int, connections: list[list[int]]) -> int:
    if len(connections) < n - 1:              # 边数不够
        return -1
    uf = UnionFind(n)
    for u, v in connections:
        uf.union(u, v)
    return uf.count - 1                       # 还需 uf.count - 1 条边连通所有


# 场景 5:岛屿数量(LC 200)— 并查集版(替代 BFS/DFS)
def num_islands_uf(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    uf = UnionFind(rows * cols)
    water_cnt = 0

    def idx(r, c):
        return r * cols + c

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "0":
                water_cnt += 1
                continue
            for dr, dc in [(1, 0), (0, 1)]:  # 只向右、向下,避免重复合并
                nr, nc = r + dr, c + dc
                if nr < rows and nc < cols and grid[nr][nc] == "1":
                    uf.union(idx(r, c), idx(nr, nc))
    return uf.count - water_cnt


# 场景 6:账户合并(LC 721)— 并查集 + 字典映射
def accounts_merge(accounts: list[list[str]]) -> list[list[str]]:
    uf = UnionFind(len(accounts))            # 节点是账户下标
    email_to_name = {}
    email_to_id = {}                          # email -> 最早出现该 email 的账户 id

    for i, acc in enumerate(accounts):
        name = acc[0]
        for email in acc[1:]:
            if email not in email_to_id:
                email_to_id[email] = i
            else:
                uf.union(i, email_to_id[email])
            email_to_name[email] = name

    groups = {}
    for email, i in email_to_id.items():
        root = uf.find(i)
        groups.setdefault(root, []).append(email)

    return [[email_to_name[emails[0]]] + sorted(emails) for emails in groups.values()]


if __name__ == "__main__":
    # 场景 1
    assert find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert find_circle_num([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3

    # 场景 2
    assert equations_possible(["a==b", "b!=c", "c==a"]) is False
    assert equations_possible(["a==b", "b==c", "c==a"]) is True
    assert equations_possible(["a==b", "b!=a"]) is False

    # 场景 3
    assert find_redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
    assert find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4]

    # 场景 4
    assert make_connected(4, [[0, 1], [0, 2], [1, 2]]) == 1
    assert make_connected(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]) == 2

    # 场景 5
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands_uf(grid) == 3

    # 场景 6
    accs = [
        ["John", "johnsmith@mail.com", "john00@mail.com"],
        ["John", "johnnybravo@mail.com"],
        ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
        ["Mary", "mary@mail.com"],
    ]
    out = accounts_merge(accs)
    assert sorted([sorted(a) for a in out]) == sorted([
        ["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
        ["John", "johnnybravo@mail.com"],
        ["Mary", "mary@mail.com"],
    ])

    print("12_union_find.py: OK")
