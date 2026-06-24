"""tuple — Python 的不可变序列

C++ 对照:
    - 对应 C++ std::tuple<T1, T2, ...> 或 std::pair<T1, T2>
    - 也可对应 std::array<T, N>(固定大小)

典型 LeetCode 场景:
    - 坐标 (x, y) 作为 dict / set 的 key(因为可哈希)
    - 函数多值返回
    - 命名元组 namedtuple 提高可读性
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作              | Python                       | C++ 对照              | 复杂度
# ------------------|------------------------------|-----------------------|--------
# 创建              | (1, 2)  /  tuple([1, 2])     | make_tuple / pair     | O(n)
# 单元素元组        | (1,)  ⚠️ 必须有逗号           | 无标准对应            | O(1)
# 下标访问          | t[i]                         | get<0>(t)             | O(1)
# 切片              | t[l:r]                       | 无直接对应            | O(k)
# 长度              | len(t)                       | tuple_size            | O(1)
# 拼接              | t1 + t2                      | tuple_cat             | O(n+m)
# 重复              | t * n                        | 无标准对应            | O(n)
# 成员判断          | x in t                       | find                  | O(n)
# 计数              | t.count(x)                   | count                 | O(n)
# 解包              | a, b, c = t                  | tie(a,b,c) = t        | O(1)
# 解包(部分)        | a, *rest, last = t            | 无直接对应            | O(n)


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ----- 1. 初始化 -----
t = ()                                  # 空元组
t = (1,)                                # 单元素元组 ⚠️ 逗号不可省
t = (1, 2, 3)
t = tuple([1, 2, 3])                    # 从 list 转
t = tuple("abc")                        # ('a', 'b', 'c')

# 命名元组(namedtuple)— 来自 collections
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(1, 2)
p.x, p.y                # 1, 2
p[0], p[1]              # 1, 2  (仍是元组,支持下标)
# 等价于普通 tuple 的所有操作
p == (1, 2)             # True

# namedtuple 也支持关键字参数、_replace、_asdict
p2 = p._replace(x=10)   # Point(x=10, y=2)
p._asdict()             # {'x': 1, 'y': 2}

# ----- 2. 解包 -----
t = (1, 2, 3)
a, b, c = t             # 1, 2, 3

# 部分解包(用 * 收集剩余)
first, *middle, last = (1, 2, 3, 4, 5)   # first=1, middle=[2,3,4], last=5
a, b, *rest = (1, 2, 3, 4)              # a=1, b=2, rest=[3, 4]
*start, end = (1, 2, 3, 4)              # start=[1,2,3], end=4

# 函数多值返回(本质是返回 tuple)
def min_max(arr):
    return min(arr), max(arr)

lo, hi = min_max([3, 1, 4, 1, 5])       # lo=1, hi=5

# ----- 3. 作为 dict / set 的 key -----
# 因为 tuple 不可变且可哈希,可以作为 dict / set 的 key
visited = {(0, 0): "start"}
points = {(0, 0), (1, 1), (2, 0)}        # set of (x, y) 坐标点
# ⚠️ 元组里如果含可变元素(list 等),则该 tuple 不可哈希
# bad = {([1, 2],)}                      # TypeError: unhashable type: 'list'

# ----- 4. 与 list 性能对比 -----
# tuple:不可变,可哈希,内存占用略小,创建比 list 稍快
# list:可变,可增删,通用性更强
# 题目里若不需要修改序列,优先用 tuple(语义清晰、稍快)

import sys
sys.getsizeof((1, 2, 3))      # 比等价 list 小一点
sys.getsizeof([1, 2, 3])

# ----- 5. 排序时按 tuple 多字段 -----
intervals = [[1, 3], [2, 6], [8, 10]]
# 按首元素升序,首元素相同按末元素升序 → 默认 tuple 排序行为
intervals.sort(key=lambda x: (x[0], x[1]))
# 按首元素升序、末元素降序(在 key 中取负)
intervals.sort(key=lambda x: (x[0], -x[1]))


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:两数之和(返回下标 + 值的元组)
def two_sum_indexed(nums: list[int], target: int):
    """返回 (i, j, sum)"""
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            j = seen[target - x]
            return (i, j, nums[i] + nums[j])
        seen[x] = i
    return None


# 场景 2:岛屿数量(LC 200)— 用 tuple 表示坐标 (r, c) 作为访问标记
def num_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = set()
    cnt = 0

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or grid[r][c] == "0" or (r, c) in visited):
            return
        visited.add((r, c))
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                dfs(r, c)
                cnt += 1
    return cnt


# 场景 3:用 namedtuple 提升可读性 — 区间 / 节点
Interval = namedtuple("Interval", ["start", "end"])

def merge_intervals(intervals: list[Interval]) -> list[Interval]:
    intervals = sorted(intervals, key=lambda iv: iv.start)
    merged: list[Interval] = []
    for iv in intervals:
        if not merged or merged[-1].end < iv.start:
            merged.append(iv)
        else:
            merged[-1] = merged[-1]._replace(end=max(merged[-1].end, iv.end))
    return merged


# 场景 4:字母异位词分组(LC 49)— tuple 作 key
def group_anagrams(strs: list[str]) -> list[list[str]]:
    """用字符计数 tuple 作 key(26 个字母频次)"""
    groups = {}
    for s in strs:
        cnt = [0] * 26
        for c in s:
            cnt[ord(c) - ord("a")] += 1
        key = tuple(cnt)        # list 不可哈希,转 tuple
        groups.setdefault(key, []).append(s)
    return list(groups.values())


if __name__ == "__main__":
    res = two_sum_indexed([2, 7, 11, 15], 9)
    assert res == (1, 0, 9)

    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(grid) == 3

    ivs = [Interval(1, 3), Interval(2, 6), Interval(8, 10), Interval(15, 18)]
    merged = merge_intervals(ivs)
    assert merged == [Interval(1, 6), Interval(8, 10), Interval(15, 18)]

    out = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted([sorted(g) for g in out]) == sorted([
        sorted(["ate", "eat", "tea"]),
        sorted(["nat", "tan"]),
        sorted(["bat"]),
    ])
    print("05_tuple.py: OK")