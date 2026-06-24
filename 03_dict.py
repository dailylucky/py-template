"""dict — Python 的哈希映射(键值对集合)

C++ 对照:
    - 对应 C++ std::unordered_map<K, V>(哈希)
    - 也可对应 std::map<K, V>(有序,因为 Python 3.7+ dict 默认保留插入顺序)

典型 LeetCode 场景:
    - 两数之和、字母异位词分组
    - 前缀和 + 哈希查询
    - LRU 缓存(配合 OrderedDict)
"""

# ============================================================
# 一、API 速查表(复杂度平均 O(1),最坏 O(n))
# ============================================================
# 操作              | Python                       | C++ 对照                | 复杂度
# ------------------|------------------------------|-------------------------|----------
# 访问/插入/修改    | d[k] = v  /  d[k]            | m[k] = v / m[k]         | O(1)
# 安全访问          | d.get(k, default)            | m.find(k)!=end ? : def  | O(1)
# 删除键            | del d[k]  /  d.pop(k)        | m.erase(k)              | O(1)
# 弹出键值对        | d.popitem()                  | 无                      | O(1)
# 成员判断          | k in d                       | m.count(k)              | O(1)
# 长度              | len(d)                       | m.size()                | O(1)
# 获取所有键        | d.keys()                     | 无直接对应              | O(n)
# 获取所有值        | d.values()                   | 无直接对应              | O(n)
# 获取所有键值对    | d.items()                    | 无直接对应              | O(n)
# 清空              | d.clear()                    | m.clear()               | O(n)


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ----- 1. 初始化 -----
d = {}                                    # 空字典
d = dict()                                # 同上
d = {"a": 1, "b": 2, "c": 3}              # 字面量
d = dict(a=1, b=2, c=3)                   # 关键字参数(键只能是合法标识符)
d = dict([("a", 1), ("b", 2)])            # 二元可迭代对象
d = {x: x * x for x in range(5)}          # 字典推导式
d = dict.fromkeys(["a", "b", "c"], 0)     # {'a': 0, 'b': 0, 'c': 0}

# ----- 2. CRUD -----
d = {"name": "Tom", "age": 18}
d["name"]                       # 'Tom'
d["gender"] = "M"               # 添加
d["age"] = 19                   # 修改
d.get("city", "Beijing")        # 键不存在时返回默认值
d.setdefault("city", "BJ")      # 键不存在时设置并返回,存在则返回原值
del d["age"]                    # 删除
"age" in d                      # False
d.pop("name", None)             # 删除并返回值,默认 None

# ----- 3. 遍历 -----
d = {"a": 1, "b": 2, "c": 3}
for k in d:                     # 遍历键(Python 3.7+ 按插入顺序)
    pass
for v in d.values():            # 遍历值
    pass
for k, v in d.items():          # 遍历键值对
    pass

# ----- 4. 字典推导式 -----
nums = [1, 2, 3, 4]
square_map = {x: x * x for x in nums}                # {1: 1, 2: 4, 3: 9, 4: 16}
even_keys = {x: x * x for x in nums if x % 2 == 0}   # {2: 4, 4: 16}

# 反转 dict(键值互换,要求值可哈希且唯一)
inv = {v: k for k, v in d.items()}

# ----- 5. 有序性 -----
# Python 3.7+ dict 保留插入顺序 → 可当作有序 map
# 想显式操作顺序(移到末尾、弹出末尾),用 collections.OrderedDict

# ----- 6. 常用技巧 -----
# 累加计数(代替 collections.Counter)
arr = [1, 2, 2, 3, 3, 3]
cnt = {}
for x in arr:
    cnt[x] = cnt.get(x, 0) + 1

# 分组(代替 collections.defaultdict)
groups = {}
for x in arr:
    key = x % 3
    groups.setdefault(key, []).append(x)


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:两数之和(LC 1)— O(n) 哈希
def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


# 场景 2:字母异位词分组(LC 49)— 排序后作为 key
def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups = {}
    for s in strs:
        key = "".join(sorted(s))
        groups.setdefault(key, []).append(s)
    return list(groups.values())


# 场景 3:和为 K 的子数组(LC 560)— 前缀和 + 哈希
def subarray_sum(nums: list[int], k: int) -> int:
    cnt = {0: 1}
    prefix, ans = 0, 0
    for x in nums:
        prefix += x
        ans += cnt.get(prefix - k, 0)
        cnt[prefix] = cnt.get(prefix, 0) + 1
    return ans


# 场景 4:LRU 缓存(LC 146)— 用 OrderedDict
class LRUCache:
    def __init__(self, capacity: int):
        from collections import OrderedDict
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)      # 标记为最近使用
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)  # 弹出最久未使用


# 场景 5:最长连续序列(LC 128)— 集合 + 哈希优化
def longest_consecutive(nums: list[int]) -> int:
    s = set(nums)
    longest = 0
    for x in s:
        if x - 1 not in s:               # 只从序列起点开始
            cur = x
            length = 1
            while cur + 1 in s:
                cur += 1
                length += 1
            longest = max(longest, length)
    return longest


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    out = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted([sorted(g) for g in out]) == sorted([
        sorted(["ate", "eat", "tea"]),
        sorted(["nat", "tan"]),
        sorted(["bat"]),
    ])
    assert subarray_sum([1, 1, 1], 2) == 2
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)              # 淘汰 key=2
    assert cache.get(2) == -1
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    print("03_dict.py: OK")