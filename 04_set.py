"""set — Python 的无序不重复集合

C++ 对照:
    - 对应 C++ std::unordered_set<T>
    - 也可对应 std::set<T>(当 T 需排序时,Python 用 sorted(set) 或 sortedcontainers 库)

典型 LeetCode 场景:
    - 去重、存在性判断(O(1))
    - 两个数组的交集 / 并集 / 差集
    - 滑动窗口内的不重复字符
"""

# ============================================================
# 一、API 速查表(平均 O(1),最坏 O(n))
# ============================================================
# 操作              | Python                      | C++ 对照               | 复杂度
# ------------------|-----------------------------|------------------------|----------
# 添加              | s.add(x)                    | s.insert(x)            | O(1)
# 删除(抛错)        | s.remove(x)                 | s.erase(x)             | O(1)
# 删除(安全)        | s.discard(x)                | s.erase(x)(无副作用)   | O(1)
# 弹出任意          | s.pop()                     | 无标准对应             | O(1)
# 清空              | s.clear()                   | s.clear()              | O(n)
# 长度              | len(s)                      | s.size()               | O(1)
# 成员判断          | x in s                      | s.find(x)!=end         | O(1)
# 集合并            | a | b                       | 无标准对应             | O(n+m)
# 集合交            | a & b                       | 无标准对应             | O(min(n,m))
# 集合差            | a - b                       | 无标准对应             | O(n)
# 对称差            | a ^ b                       | 无标准对应             | O(n+m)
# 子集判断          | a.issubset(b) / a <= b      | 无标准对应             | O(n)
# 真子集判断        | a < b                       | 无标准对应             | O(n)
# 超集判断          | a.issuperset(b) / a >= b    | 无标准对应             | O(n)


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ----- 1. 初始化 -----
s = set()                            # 空集合(注意 {} 是空字典,不是空集合)
s = {1, 2, 3}
s = set([1, 2, 2, 3])                # {1, 2, 3}  自动去重
s = set("aabbc")                     # {'a', 'b', 'c'} 字符串转集合
s = {x for x in range(10) if x % 2}  # 集合推导式

# 去重(不保持顺序)
arr = [3, 1, 4, 1, 5, 9, 2, 6]
unique = list(set(arr))             # 顺序随机

# 去重(保持顺序)
seen = set()
ordered_unique = [x for x in arr if not (x in seen or seen.add(x))]
# seen.add(x) 永远返回 None,所以 not (... or None) 等价于 not (... or False)

# ----- 2. CRUD -----
s = {1, 2, 3}
s.add(4)                # {1, 2, 3, 4}
s.update([5, 6])        # {1, 2, 3, 4, 5, 6}  批量添加
s.remove(3)             # {1, 2, 4, 5, 6}  键不存在抛 KeyError
s.discard(99)           # 无副作用,即使不存在
x = s.pop()             # 弹出任意一个元素
3 in s                  # False

# ----- 3. 集合运算 -----
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
a | b                   # {1, 2, 3, 4, 5, 6}   并
a & b                   # {3, 4}               交
a - b                   # {1, 2}               差(a 有 b 无)
a ^ b                   # {1, 2, 5, 6}         对称差(仅在一边的)
a - {1}                 # {2, 3, 4}            移除单元素(等价 discard)

# 原地修改
a |= b                  # a = a | b
a &= b                  # a = a & b

# ----- 4. 子集/超集判断 -----
a = {1, 2}
b = {1, 2, 3}
a.issubset(b)           # True
a <= b                  # True
a < b                   # True  (真子集)
b.issuperset(a)         # True

# ----- 5. frozenset(不可变集合,可作为 dict key / set 元素) -----
fs = frozenset([1, 2, 3])
d = {fs: "value"}       # OK 作为 dict key

# ----- 6. 常见坑 -----
# - {} 不是空集合,是空字典,创建空集合必须用 set()
# - set 中元素必须是可哈希的:数字、字符串、元组 OK;list、dict、set 不行
# - set 元素不可索引访问(无序),需要顺序时转 list(sorted(s)) 或 list(s)


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:两个数组的交集(LC 349)— set 运算
def intersection(nums1: list[int], nums2: list[int]) -> list[int]:
    return list(set(nums1) & set(nums2))


# 场景 2:存在重复元素(LC 217)— O(n)
def contains_duplicate(nums: list[int]) -> bool:
    return len(nums) != len(set(nums))


# 场景 3:最长无重复子串(LC 3)— 滑动窗口 + set
def length_of_longest_substring(s: str) -> int:
    seen = set()
    left = 0
    ans = 0
    for right, c in enumerate(s):
        while c in seen:
            seen.remove(s[left])
            left += 1
        seen.add(c)
        ans = max(ans, right - left + 1)
    return ans


# 场景 4:快乐数(LC 202)— set 检测循环
def is_happy(n: int) -> bool:
    def next_num(x: int) -> int:
        s = 0
        while x:
            d = x % 10
            s += d * d
            x //= 10
        return s

    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = next_num(n)
    return n == 1


# 场景 5:单词拆分(LC 139)— set 查字典
def word_break(s: str, word_dict: list[str]) -> bool:
    word_set = set(word_dict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    return dp[n]


if __name__ == "__main__":
    assert sorted(intersection([1, 2, 2, 1], [2, 2])) == [2]
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert is_happy(19) is True
    assert is_happy(2) is False
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    print("04_set.py: OK")