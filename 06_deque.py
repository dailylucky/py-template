"""collections.deque — 双端队列

C++ 对照:
    - 对应 C++ std::deque<T>(双端队列)
    - 区别:list.pop(0) 是 O(n),deque.popleft() 是 O(1)

典型 LeetCode 场景:
    - BFS(队列)
    - 单调队列(滑动窗口最大值 / 最小值)
    - 实现栈(append/pop)
"""

# ============================================================
# 一、API 速查表(头尾操作 O(1),中间操作 O(n))
# ============================================================
# 操作              | Python                       | C++ 对照              | 复杂度
# ------------------|------------------------------|-----------------------|--------
# 右端添加          | dq.append(x)                 | dq.push_back(x)       | O(1)
# 左端添加          | dq.appendleft(x)            | dq.push_front(x)      | O(1)
# 右端弹出          | dq.pop()                     | dq.pop_back()         | O(1)
# 左端弹出          | dq.popleft()                 | dq.pop_front()        | O(1) ★
# 右端扩展          | dq.extend(iter)              | dq.insert(end, ...)   | O(k)
# 左端扩展          | dq.extendleft(iter)          | dq.insert(begin, ...) | O(k)
# 长度              | len(dq)                      | dq.size()             | O(1)
# 清空              | dq.clear()                   | dq.clear()            | O(n)
# 旋转(右 k)        | dq.rotate(k)                 | 无直接对应            | O(k)
# 限制最大长度      | deque(maxlen=N)              | 无标准对应            | O(1)
# 下标访问          | dq[i]                        | dq[i]                 | O(n) ⚠️


# ============================================================
# 二、常用操作代码片段
# ============================================================

from collections import deque

# ----- 1. 初始化 -----
dq = deque()                          # 空队列
dq = deque([1, 2, 3])                 # 从 list 创建
dq = deque([1, 2, 3], maxlen=5)       # 限制最大长度,超出会自动丢弃另一端

# ----- 2. CRUD -----
dq = deque([1, 2, 3])
dq.append(4)             # deque([1, 2, 3, 4])
dq.appendleft(0)         # deque([0, 1, 2, 3, 4])
dq.pop()                 # 4, dq -> deque([0, 1, 2, 3])
dq.popleft()             # 0, dq -> deque([1, 2, 3])
dq.extend([4, 5])        # deque([1, 2, 3, 4, 5])
dq.extendleft([0, -1])   # deque([-1, 0, 1, 2, 3, 4, 5])  ⚠️ 反序加入

# ----- 3. 用作栈 -----
stack = deque()
x = 1
stack.append(x)          # 压栈
stack.pop()              # 出栈 → 等价于 list 的栈用法,但 list 末尾操作已 O(1)

# ----- 4. 用作队列(BFS 必备) -----
# 典型 BFS 框架:
#   queue = deque([start])
#   visited = {start}
#   while queue:
#       node = queue.popleft()         # BFS 关键
#       for nb in neighbors(node):
#           if nb not in visited:
#               visited.add(nb)
#               queue.append(nb)

def _bfs_demo():
    """可独立运行的 BFS 演示"""
    graph = {0: [1, 2], 1: [2], 2: [0, 3], 3: []}
    start = 0
    queue = deque([start])
    visited = {start}
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nb in graph[node]:
            if nb not in visited:
                visited.add(nb)
                queue.append(nb)
    return order

_bfs_demo()

# ----- 5. 滑动窗口固定大小 -----
# maxlen=N 时,append 后超过 N 会自动丢弃最左元素
window = deque(maxlen=3)
for x in [1, 2, 3, 4, 5]:
    window.append(x)
    # window 依次是 [1], [1,2], [1,2,3], [2,3,4], [3,4,5]

# ----- 6. 单调队列(单调递减,队首为最大值) -----
def monotonic_deque_demo(nums):
    """单调队列模板:保持队首始终是窗口内的最大值"""
    dq = deque()              # 存下标
    res = []
    for i, x in enumerate(nums):
        # 弹出队尾所有 <= 当前值的下标(它们永远不可能成为最大值)
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        # 弹出队首已离开窗口的下标
        if dq[0] <= i - 3:    # 假设窗口大小为 3
            dq.popleft()
        res.append(nums[dq[0]])
    return res

# ----- 7. 旋转 -----
dq = deque([1, 2, 3, 4, 5])
dq.rotate(2)        # deque([4, 5, 1, 2, 3])  右旋 2
dq.rotate(-1)       # deque([5, 1, 2, 3, 4])  左旋 1


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:滑动窗口最大值(LC 239)— 单调队列 O(n)
def max_sliding_window(nums: list[int], k: int) -> list[int]:
    dq = deque()              # 存下标,对应值单调递减
    res = []
    for i, x in enumerate(nums):
        # 移除队尾 <= 当前值的下标
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        # 移除已离开窗口的队首
        if dq[0] <= i - k:
            dq.popleft()
        # 窗口形成后开始记录答案
        if i >= k - 1:
            res.append(nums[dq[0]])
    return res


# 场景 2:二叉树的层序遍历(LC 102)— BFS
def level_order(root) -> list[list[int]]:
    """LeetCode 风格:用 None 表示空节点;此函数只演示 BFS 框架"""
    if root is None:
        return []

    class Node:
        def __init__(self, val=0, left=None, right=None):
            self.val, self.left, self.right = val, left, right

    res = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        res.append(level)
    return res


# 场景 3:岛屿数量(LC 200)— BFS 版
def num_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()
    cnt = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                cnt += 1
                queue = deque([(r, c)])
                visited.add((r, c))
                while queue:
                    cr, cc = queue.popleft()
                    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        nr, nc = cr + dr, cc + dc
                        if (0 <= nr < rows and 0 <= nc < cols
                                and grid[nr][nc] == "1"
                                and (nr, nc) not in visited):
                            visited.add((nr, nc))
                            queue.append((nr, nc))
    return cnt


# 场景 4:用 deque 实现栈,验证括号(LC 20)
def is_valid_parentheses(s: str) -> bool:
    dq = deque()
    pairs = {")": "(", "]": "[", "}": "{"}
    for c in s:
        if c in "([{":
            dq.append(c)
        elif c in ")]}":
            if not dq or dq.pop() != pairs[c]:
                return False
    return not dq


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]

    # 自造一个二叉树测试 BFS
    class Node:
        def __init__(self, val=0, left=None, right=None):
            self.val, self.left, self.right = val, left, right

    root = Node(3, Node(9), Node(20, Node(15), Node(7)))
    assert level_order(root) == [[3], [9, 20], [15, 7]]

    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(grid) == 3

    assert is_valid_parentheses("()[]{}") is True
    assert is_valid_parentheses("([)]") is False
    assert is_valid_parentheses("{[]}") is True
    print("06_deque.py: OK")