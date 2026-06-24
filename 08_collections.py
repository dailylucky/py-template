"""collections 工具箱 — defaultdict / Counter / OrderedDict / namedtuple

C++ 对照:
    - defaultdict -> std::unordered_map<K, std::vector<V>> 等组合
    - Counter -> 没有直接对应,通常 std::map<K, int> + 遍历计数
    - OrderedDict -> std::map<K, V>(但 Python 3.7+ 普通 dict 已基本有序)
    - namedtuple -> std::tuple 的可读版本,或 struct

典型 LeetCode 场景:
    - defaultdict:邻接表、分组、计数避免 KeyError
    - Counter:频次统计、找多数元素、判断异位词
    - OrderedDict:LRU 缓存
    - namedtuple:提升返回值的可读性
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 类型              | Python                                  | 核心方法
# ------------------|-----------------------------------------|---------------------------
# defaultdict       | collections.defaultdict(factory)        | d[k] 不存在时自动创建 factory()
# Counter           | collections.Counter(iter)               | most_common、elements、运算
# OrderedDict       | collections.OrderedDict()               | move_to_end、popitem(last)
# namedtuple        | collections.namedtuple(name, fields)    | _replace、_asdict


# ============================================================
# 二、常用操作代码片段
# ============================================================

from collections import defaultdict, Counter, OrderedDict, namedtuple

# ====== defaultdict ======
# 1. 默认值是 list → 自动建空 list,避免 KeyError
dd = defaultdict(list)
dd["fruits"].append("apple")
dd["fruits"].append("banana")
dd["vegs"].append("carrot")           # 第一次访问自动创建 []
# dd["missing"]                       # []  (而非 KeyError)

# 2. 默认值是 int → 自动累加
cnt = defaultdict(int)
for c in "abracadabra":
    cnt[c] += 1
# cnt['a'] == 5

# 3. 默认值是 set → 自动去重
groups = defaultdict(set)
groups["even"].add(2)
groups["even"].add(4)

# 4. 常见 factory
defaultdict(list)              # []
defaultdict(set)               # set()
defaultdict(int)               # 0
defaultdict(float)             # 0.0
defaultdict(str)               # ''
defaultdict(dict)              # {}

# ====== Counter ======
c = Counter("abracadabra")
# Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
c.most_common(2)                # [('a', 5), ('b', 2)]   按频次降序
c.most_common()                 # 全部,降序

c = Counter(a=3, b=1, c=-2)
list(c.elements())              # ['a', 'a', 'a', 'b']   忽略计数 <=0 的元素

# Counter 运算
a = Counter(a=3, b=1)
b = Counter(a=1, b=2)
a + b                            # Counter({'a': 4, 'b': 3})
a - b                            # Counter({'a': 2})  负数会被去掉
a & b                            # Counter({'a': 1, 'b': 1})  min
a | b                            # Counter({'a': 3, 'b': 2})  max

# ====== OrderedDict ======
# Python 3.7+ 普通 dict 已保留插入顺序,OrderedDict 的独特方法:
od = OrderedDict()
od["a"] = 1
od["b"] = 2
od["c"] = 3
od.move_to_end("a")              # 移到末尾: a 变成最新插入
od.move_to_end("a", last=False)  # 移到头部
od.popitem(last=False)           # 弹出头部(最旧)
od.popitem(last=True)            # 弹出尾部(最新),与 dict.popitem() 等价

# ====== namedtuple ======
Point = namedtuple("Point", ["x", "y"])
p = Point(1, 2)
p.x                              # 1
p[0]                             # 1  (仍是 tuple)
p._replace(y=20)                 # Point(x=1, y=20)
p._asdict()                      # {'x': 1, 'y': 2}
Point(x=3, y=4)                  # 关键字构造

# 也可继承 / 添加方法
class Point3D(Point):
    def __repr__(self):
        return f"Point3D({self.x}, {self.y})"


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:字母异位词分组(LC 49)— defaultdict(list)
def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())


# 场景 2:多数元素(LC 169)— Counter
def majority_element(nums: list[int]) -> int:
    cnt = Counter(nums)
    return cnt.most_common(1)[0][0]


# 场景 3:前 K 个高频元素(LC 347)— Counter + heapq
import heapq
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    cnt = Counter(nums)
    # 最小堆,堆顶是当前最小的频率
    heap = [(-freq, num) for num, freq in cnt.items()]
    heapq.heapify(heap)
    return [heapq.heappop(heap)[1] for _ in range(k)]


# 场景 4:LRU 缓存(LC 146)— OrderedDict
class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)


# 场景 5:课程表(LC 207)— defaultdict(list) 作邻接表 + 入度表
def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    graph = defaultdict(list)
    indeg = [0] * num_courses
    for a, b in prerequisites:
        graph[b].append(a)
        indeg[a] += 1
    q = collections.deque([i for i, d in enumerate(indeg) if d == 0])
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return visited == num_courses


if __name__ == "__main__":
    out = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted([sorted(g) for g in out]) == sorted([
        sorted(["ate", "eat", "tea"]),
        sorted(["nat", "tan"]),
        sorted(["bat"]),
    ])
    assert majority_element([3, 2, 3]) == 3
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]

    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1

    import collections
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    print("08_collections.py: OK")