"""itertools — 迭代器工具箱

C++ 对照:
    - 没有直接对应,但部分函数对应 <algorithm> 中的常见操作
    - accumulate ~ std::partial_sum
    - permutations / combinations ~ std::next_permutation / 组合生成

典型 LeetCode 场景:
    - 前缀和(accumulate)
    - 扁平化二维列表(chain.from_iterable)
    - 全排列、子集(permutations / combinations / product)
    - 相邻分组(groupby)
"""

# ============================================================
# 一、API 速查表(返回的都是迭代器,通常用 list() 转为 list)
# ============================================================
# 函数                            | 说明                                  | 时间/空间复杂度
# --------------------------------|---------------------------------------|--------
# accumulate(iter, func=add)      | 累积运算,默认加法                     | O(n)
# chain(*iterables)               | 串联多个迭代器                        | O(n)
# chain.from_iterable(iterables)  | 把二维序列扁平化                      | O(n)
# combinations(iter, r)           | 组合(r 个元素,顺序无关)              | O(C(n,r))
# combinations_with_replacement   | 组合(允许重复)                        | O(C(n+r-1,r))
# permutations(iter, r=None)      | 排列(r 个元素,顺序有关)              | O(P(n,r))
# product(*iterables, repeat=1)   | 笛卡尔积                              | O(∏)
# groupby(iter, key=None)         | 相邻分组(需先按 key 排序!)            | O(n)
# islice(iter, start, stop, step) | 切片(惰性,避免内存)                   | O(k)
# tee(iter, n=2)                  | 复制迭代器 n 份                       | O(n)
# zip_longest(*iter, fillvalue)   | 长度不一致时用 fillvalue 填充         | O(n)
# count(start=0, step=1)          | 无限计数器                            | O(1)
# cycle(iter)                     | 无限循环                              | O(1)
# repeat(elem, times=None)        | 重复元素                              | O(1)
# filterfalse(func, iter)         | func 为 False 的元素                  | O(n)
# dropwhile(func, iter)           | 跳过 func 为 True 的开头              | O(n)
# takewhile(func, iter)           | 取 func 为 True 的开头                | O(n)
# starmap(func, iter)             | map 的"展开参数"版本                  | O(n)


# ============================================================
# 二、常用操作代码片段
# ============================================================

import itertools as it
import operator

# ====== accumulate ======
# 默认累加(等价前缀和)
list(it.accumulate([1, 2, 3, 4, 5]))                  # [1, 3, 6, 10, 15]

# 自定义运算(累乘)
list(it.accumulate([1, 2, 3, 4], operator.mul))      # [1, 2, 6, 24]

# 字符串累积
list(it.accumulate("abcd"))                          # ['a', 'ab', 'abc', 'abcd']

# ====== chain ======
list(it.chain([1, 2], [3, 4], [5]))                   # [1, 2, 3, 4, 5]
list(it.chain.from_iterable([[1, 2], [3, 4], [5]]))  # [1, 2, 3, 4, 5] 扁平化

# 扁平化二维 list — chain 比 sum 快很多
nested = [[1, 2], [3, 4], [5, 6]]
# bad:  sum(nested, [])        # O(n²)
# good: list(it.chain(*nested)) 或 list(it.chain.from_iterable(nested))

# ====== permutations / combinations / product ======
list(it.permutations("abc", 2))                       # [('a','b'),('a','c'),('b','a'),('b','c'),('c','a'),('c','b')] 6 个
list(it.combinations("abc", 2))                       # [('a','b'),('a','c'),('b','c')] 3 个
list(it.combinations_with_replacement("ab", 2))       # [('a','a'),('a','b'),('b','b')]
list(it.product([0, 1], repeat=3))                    # 8 个 0/1 三元组 [(0,0,0),(0,0,1),...]
list(it.product([1, 2], ["a", "b"]))                  # 笛卡尔积 [(1,'a'),(1,'b'),(2,'a'),(2,'b')]

# ====== groupby ======
# ⚠️ 必须先按 key 排序才能正确分组(只对相邻的相同 key 分组)
data = sorted([("a", 1), ("b", 2), ("a", 3), ("b", 4)])   # 先排序
for key, group in it.groupby(data, key=lambda x: x[0]):
    print(key, list(group))
# a [('a', 1), ('a', 3)]
# b [('b', 2), ('b', 4)]

# ====== islice / tee ======
# islice:惰性切片,适合处理大文件/大流
list(it.islice(range(1000000), 5))                    # [0, 1, 2, 3, 4]
list(it.islice(range(10), 2, 8, 2))                   # [2, 4, 6]

# tee:把一个迭代器"复制"成多份独立使用
a, b = it.tee(range(5), 2)
list(a), list(b)                                      # ([0, 1, 2, 3, 4], [0, 1, 2, 3, 4])

# ====== zip_longest ======
list(it.zip_longest([1, 2, 3], ["a", "b"], fillvalue=0))
# [(1, 'a'), (2, 'b'), (3, 0)]

# ====== 其他常用 ======
it.count(10, 2)                                       # 从 10 开始、步长 2 的无限迭代器
it.cycle([1, 2, 3])                                   # 1,2,3,1,2,3,1,2,3,...
list(it.repeat("x", 3))                               # ['x', 'x', 'x']


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:子集(LC 78)— combinations 思想
def subsets(nums: list[int]) -> list[list[int]]:
    res = []
    for r in range(len(nums) + 1):
        for combo in it.combinations(nums, r):
            res.append(list(combo))
    return res


# 场景 2:全排列(LC 46)— permutations
def permute(nums: list[int]) -> list[list[int]]:
    return [list(p) for p in it.permutations(nums)]


# 场景 3:扁平化嵌套列表(LC 341 简化版)— chain.from_iterable
def flatten(nested: list[list]) -> list:
    return list(it.chain.from_iterable(nested))


# 场景 4:按字符长度分组字符串(LC 49 变体)— groupby
def group_by_length(strs: list[str]) -> dict[int, list[str]]:
    groups = {}
    sorted_strs = sorted(strs, key=len)            # 必须先按 key 排序
    for length, group in it.groupby(sorted_strs, key=len):
        groups[length] = list(group)
    return dict(sorted(groups.items()))            # 按长度升序


# 场景 5:笛卡尔积生成所有状态(LC 17 电话号码)— product
def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []
    phone = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
             "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    groups = [phone[d] for d in digits]
    return ["".join(p) for p in it.product(*groups)]


# 场景 6:用 accumulate 求前缀和 O(n)
def running_sum(nums: list[int]) -> list[int]:
    return list(it.accumulate(nums))


if __name__ == "__main__":
    assert sorted([sorted(s) for s in subsets([1, 2, 3])]) == sorted([
        sorted(s) for s in [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
    ])
    assert sorted([sorted(p) for p in permute([1, 2, 3])]) == sorted([
        sorted(p) for p in [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    ])
    assert flatten([[1, 2], [3, 4], [5, 6]]) == [1, 2, 3, 4, 5, 6]

    g = group_by_length(["dog", "cat", "bat", "bird"])
    # 稳定排序保留原顺序,所以长度 3 的字符串顺序是 ["dog", "cat", "bat"]
    assert g == {3: ["dog", "cat", "bat"], 4: ["bird"]}

    assert sorted(letter_combinations("23")) == sorted(["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"])

    assert running_sum([1, 2, 3, 4, 5]) == [1, 3, 6, 10, 15]
    print("10_itertools.py: OK")