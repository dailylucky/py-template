# Python3 LeetCode 速查手册

> 从 C++ 切换到 Python3 时的刷题速查手册。每个文件聚焦一个数据结构 / 工具,按 LeetCode 刷题场景组织。

## 速查索引

| 文件 | 数据结构 | LeetCode 高频场景 |
|------|---------|-----------------|
| `01_list.py` | `list` | 双指针、滑动窗口、排序、子数组、前缀和、差分 |
| `02_string.py` | `str` | 回文、子串、字符计数、字符串匹配 |
| `03_dict.py` | `dict` | 两数之和、字母异位词、LRU、前缀和查询 |
| `04_set.py` | `set` | 去重、存在性判断、集合运算 |
| `05_tuple.py` | `tuple` | 坐标、命名元组、多值返回 |
| `06_deque.py` | `collections.deque` | BFS、单调队列、滑动窗口最大值 |
| `07_heapq.py` | `heapq` | TopK、第K大、Dijkstra、合并有序链表、丑数 |
| `08_collections.py` | `defaultdict` / `Counter` / `OrderedDict` / `namedtuple` | 分组、频次统计、LRU |
| `09_bisect.py` | `bisect` | 二分搜索、搜索插入位置、左/右边界 |
| `10_itertools.py` | `accumulate` / `groupby` / `permutations` / `combinations` / `product` / `chain` | 排列组合、前缀和迭代、扁平化 |
| `11_array.py` | `array.array` | 大量同类型数值的紧凑存储(了解即可) |

## 常用 import 速查

```python
from collections import deque, defaultdict, Counter, OrderedDict, namedtuple, ChainMap
import heapq
from heapq import heappush, heappop, heapify, nlargest, nsmallest
import bisect
from bisect import bisect_left, bisect_right, insort_left, insort_right
import itertools
from itertools import accumulate, groupby, permutations, combinations, product, chain, islice
import array
```

## C++ → Python 性能差异

- Python 解释执行,单操作常数比 C++ 大约慢 **10–50 倍**;若题目对时间极敏感(例如 n > 10^5 且操作密集),需考虑用 `numpy`、`cython` 或改算法
- Python 的 `for` 循环比 C++ 慢得多,**优先使用** 列表推导式、内置函数(`sum`/`max`/`min`/`any`/`all`/`sorted`)
- Python 没有显式的引用传递,基本类型(`int`/`str`/`tuple`)传值不可变,容器(`list`/`dict`/`set`)传引用

## 使用方法

每个文件结构统一:

1. **API 速查表** — 方法名 / C++ 对照 / 复杂度
2. **常用操作代码片段** — 可直接复制的语法
3. **典型 LeetCode 场景** — 完整可运行函数 + `__main__` 自测

```bash
# 运行任一文件(自测会输出结果)
python3 01_list.py

# 批量语法检查
for f in *.py; do python3 -c "import ast; ast.parse(open('$f').read())" && echo "OK: $f"; done
```