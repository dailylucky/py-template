"""list — Python 的动态数组,几乎所有题目的基础容器

C++ 对照:
    - 对应 C++ std::vector<T>
    - 区别:可存任意类型元素、可任意扩容、append O(1) 均摊

典型 LeetCode 场景:
    - 双指针、滑动窗口、排序、子数组、子序列
    - 前缀和、差分数组、二维数组
"""

# ============================================================
# 一、API 速查表(复杂度)
# ============================================================
# 操作              | Python                  | C++ 对照             | 时间复杂度
# ------------------|-------------------------|----------------------|----------
# 末尾添加          | list.append(x)          | vec.push_back(x)     | O(1) 均摊
# 末尾弹出          | list.pop()              | vec.pop_back()       | O(1)
# 头部插入          | list.insert(0, x)       | vec.insert(begin,x)  | O(n)
# 头部弹出          | list.pop(0)             | vec.front+erase      | O(n) ⚠️
# 按值删除首个      | list.remove(x)          | find+erase           | O(n)
# 按下标删除        | del list[i]             | vec.erase(it)        | O(n)
# 按下标访问        | list[i]                 | vec[i]               | O(1)
# 切片              | list[l:r:step]          | 无直接对应           | O(k)
# 长度              | len(list)               | vec.size()           | O(1)
# 元素计数          | list.count(x)           | count(v.begin,v.end) | O(n)
# 元素查找          | list.index(x)           | find                 | O(n)
# 反转              | list.reverse()          | reverse              | O(n)
# 原地排序          | list.sort(key=...)      | sort                 | O(n log n)
# 合并              | list1 + list2           | insert               | O(n+m)
# 成员判断          | x in list               | find != end          | O(n)


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ----- 1. 初始化 -----
n = 5
arr = [0] * n                # [0, 0, 0, 0, 0]
arr = [i for i in range(n)]  # [0, 1, 2, 3, 4]
arr = [i * 2 for i in range(n) if i % 2 == 0]  # [0, 4, 8]  (列表推导式 + 条件)
arr = list(range(1, n + 1))  # [1, 2, 3, 4, 5]

# 二维数组初始化(⚠️ 坑:不要用 [[0]*m]*n,会产生行引用)
m, n = 3, 4
matrix = [[0] * m for _ in range(n)]      # 正确:每行独立
# matrix = [[0] * m] * n                  # 错误:每行指向同一 list

# 从输入构造
nums = list(map(int, "1 2 3 4".split()))  # [1, 2, 3, 4]
chars = list("abc")                        # ['a', 'b', 'c']

# ----- 2. 增删改查 -----
arr = [1, 2, 3]
arr.append(4)           # [1, 2, 3, 4]
arr.extend([5, 6])      # [1, 2, 3, 4, 5, 6]
arr.insert(0, 0)        # [0, 1, 2, 3, 4, 5, 6]
arr.pop()               # 6, arr -> [0, 1, 2, 3, 4, 5]
arr.pop(0)              # 0, arr -> [1, 2, 3, 4, 5]   O(n) ⚠️
arr.remove(3)           # 删除首个 3, arr -> [1, 2, 4, 5]
del arr[0]              # arr -> [2, 4, 5]
arr.index(4)            # 1
arr.count(4)            # 1
4 in arr                # True

# ----- 3. 遍历 -----
arr = [10, 20, 30]
for x in arr:           # 直接遍历元素
    pass
for i, x in enumerate(arr):           # (下标, 元素)
    pass
for i in range(len(arr)):             # 仅下标
    pass
for a, b in zip([1, 2, 3], [4, 5, 6]):  # 并行遍历
    pass

# ----- 4. 排序 -----
arr = [3, 1, 4, 1, 5, 9, 2, 6]
arr.sort()                       # 原地升序, arr -> [1, 1, 2, 3, 4, 5, 6, 9]
arr.sort(reverse=True)           # 原地降序
arr.sort(key=lambda x: -x)       # 自定义 key(等价于 reverse=True)
arr.sort(key=lambda x: (x % 3, x))  # 多级排序

# sorted 返回新列表(不修改原列表)
sorted_arr = sorted([3, 1, 2])   # [1, 2, 3],原 list 不变

# 按字典序排序字符串列表
words = ["apple", "banana", "cherry"]
words.sort(key=len)              # 按长度

# 自定义对象排序
intervals = [[1, 3], [2, 6], [8, 10]]
intervals.sort(key=lambda x: x[0])  # 按首元素升序

# ----- 5. 切片 -----
arr = [0, 1, 2, 3, 4, 5]
arr[1:4]          # [1, 2, 3]        前闭后开
arr[:3]           # [0, 1, 2]
arr[3:]           # [3, 4, 5]
arr[::2]          # [0, 2, 4]        步长
arr[::-1]         # [5, 4, 3, 2, 1, 0] 反转
arr[-1]           # 5                负索引

# ⚠️ 浅拷贝陷阱:切片产生新 list,但元素是引用
nested = [[1, 2], [3, 4]]
shallow = nested[:]
shallow[0][0] = 99   # nested[0][0] 也变成 99!
import copy
deep = copy.deepcopy(nested)  # 深拷贝

# ----- 6. 列表推导式 vs 生成器表达式 -----
squares_list = [x * x for x in range(10)]      # list,可重复迭代
squares_gen  = (x * x for x in range(10))      # generator,惰性求值、不可重复迭代
sum(x * x for x in range(10))                   # 直接传入 sum 等内置函数,节省内存

# ----- 7. 常用内置函数配合 list -----
arr = [3, 1, 4, 1, 5, 9, 2, 6]
min(arr)             # 1
max(arr)             # 9
sum(arr)             # 31
any(x > 5 for x in arr)   # True (任一满足)
all(x > 0 for x in arr)   # True (全部满足)
list(map(lambda x: x*2, arr))    # [6, 2, 8, 2, 10, 18, 4, 12]
list(filter(lambda x: x>3, arr)) # [4, 5, 9, 6]


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:两数之和(LC 1)— 哈希法(O(n))
def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # 值 -> 下标
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


# 场景 2:三数之和(LC 15)— 排序 + 双指针(O(n²))
def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    res = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue  # 跳过重复
        if nums[i] > 0:
            break
        left, right = i + 1, n - 1
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s == 0:
                res.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif s < 0:
                left += 1
            else:
                right -= 1
    return res


# 场景 3:前缀和(LC 560 子数组和为 K 的个数)— O(n)
def subarray_sum(nums: list[int], k: int) -> int:
    cnt = {0: 1}
    prefix = 0
    ans = 0
    for x in nums:
        prefix += x
        ans += cnt.get(prefix - k, 0)
        cnt[prefix] = cnt.get(prefix, 0) + 1
    return ans


# 场景 4:差分数组(LC 1094 拼车)— 区间加法 O(1) 修改、O(n) 还原
def car_pooling(trips: list[list[int]], capacity: int) -> bool:
    """trips = [num_passengers, start_location, end_location]"""
    diff = [0] * 1001
    for p, start, end in trips:
        diff[start] += p
        diff[end] -= p
    cur = 0
    for x in diff:
        cur += x
        if cur > capacity:
            return False
    return True


# 场景 5:区间合并(LC 56)— 排序 + 一次扫描
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])
    merged = []
    for cur in intervals:
        if not merged or merged[-1][1] < cur[0]:
            merged.append(cur)
        else:
            merged[-1][1] = max(merged[-1][1], cur[1])
    return merged


if __name__ == "__main__":
    # 自测
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert sorted(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert subarray_sum([1, 1, 1], 2) == 2
    assert car_pooling([[2, 1, 5], [3, 3, 7]], 4) is False
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    print("01_list.py: OK")