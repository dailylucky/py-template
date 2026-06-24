"""bisect — 二分查找(在有序序列上)

C++ 对照:
    - 对应 C++ std::binary_search / std::lower_bound / std::upper_bound
    - 区别:Python bisect 操作 list,C++ 是迭代器
    - 注意:Python 没有内置平衡 BST,需要 O(log n) 插入删除时,可用 sortedcontainers(非标准库)

典型 LeetCode 场景:
    - 二分搜索(搜索插入位置、寻找边界)
    - 在有序数组中查找
    - 旋转数组搜索、寻找峰值
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作                          | Python                          | C++ 对照                  | 复杂度
# ------------------------------|---------------------------------|---------------------------|--------
# 查找插入点(左侧)              | bisect.bisect_left(a, x)        | lower_bound(a, x)         | O(log n)
# 查找插入点(右侧)              | bisect.bisect_right(a, x)       | upper_bound(a, x)         | O(log n)
# 查找并插入(左侧)              | bisect.insort_left(a, x)        | a.insert(it, x)           | O(n)
# 查找并插入(右侧)              | bisect.insort_right(a, x)       | a.insert(it, x)           | O(n)
# 等价别名                      | bisect = bisect_right           |                           |
#                               | bisect.bisect = bisect_right    |                           |

# bisect_left vs bisect_right 区别(在重复元素时):
# a = [1, 2, 2, 2, 3]
# bisect_left(a, 2)  -> 1   (指向第一个 2)
# bisect_right(a, 2) -> 4   (指向第一个 > 2 的位置)


# ============================================================
# 二、常用操作代码片段
# ============================================================

import bisect

# ----- 1. 基础 -----
a = [1, 3, 4, 4, 6, 8]
bisect.bisect_left(a, 4)     # 2
bisect.bisect_right(a, 4)    # 4
bisect.bisect(a, 4)          # 4  (同 bisect_right)

# 找不到时返回应插入位置
bisect.bisect_left(a, 5)     # 4
bisect.bisect_left(a, 0)     # 0
bisect.bisect_left(a, 9)     # 6

# ----- 2. 插入并保持有序 -----
a = [1, 3, 4, 4, 6, 8]
bisect.insort_left(a, 4)     # [1, 3, 4, 4, 4, 6, 8]
bisect.insort_right(a, 5)    # [1, 3, 4, 4, 4, 5, 6, 8]
# ⚠️ insort 是 O(n),因为要在 list 中插入。若频繁插入,改用 sortedcontainers.SortedList

# ----- 3. 标准二分模板(返回下标,不存在返回 -1) -----
def binary_search(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2     # ⚠️ 大量数据时 lo + (hi - lo) // 2 防溢出(Python 无所谓)
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

# ----- 4. 左边界模板(找第一个 >= target 的下标) -----
def lower_bound(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr)          # 注意 hi = len(arr),不是 len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo                     # 可能等于 len(arr)

# ----- 5. 右边界模板(找第一个 > target 的下标) -----
def upper_bound(arr: list[int], target: int) -> int:
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:搜索插入位置(LC 35)— 直接 bisect_left
def search_insert(nums: list[int], target: int) -> int:
    return bisect.bisect_left(nums, target)


# 场景 2:在排序数组中查找元素的第一个和最后一个位置(LC 34)
def search_range(nums: list[int], target: int) -> list[int]:
    left = bisect.bisect_left(nums, target)
    right = bisect.bisect_right(nums, target) - 1
    if left <= right < len(nums) and nums[left] == target:
        return [left, right]
    return [-1, -1]


# 场景 3:寻找峰值(LC 162)— O(log n) 二分
def find_peak_element(nums: list[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1              # 峰值在右侧
        else:
            hi = mid                  # 峰值在 mid 或左侧
    return lo


# 场景 4:搜索旋转排序数组(LC 33)— 二分变体
def search_rotated(nums: list[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:     # 左半有序
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                          # 右半有序
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# 场景 5:Sqrt(x)(LC 69)— 二分找整数平方根
def my_sqrt(x: int) -> int:
    if x < 2:
        return x
    lo, hi = 1, x // 2
    while lo <= hi:
        mid = (lo + hi) // 2
        sq = mid * mid
        if sq == x:
            return mid
        elif sq < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi


if __name__ == "__main__":
    assert search_insert([1, 3, 5, 6], 5) == 2
    assert search_insert([1, 3, 5, 6], 2) == 1
    assert search_insert([1, 3, 5, 6], 7) == 4

    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]

    # 峰值测试:任意相邻不等
    nums = [1, 2, 3, 1]
    i = find_peak_element(nums)
    assert i > 0 and nums[i] > nums[i - 1]
    nums = [1, 2, 1, 3, 5, 6, 4]
    i = find_peak_element(nums)
    assert i > 0 and i < len(nums) - 1 and nums[i] > nums[i - 1] and nums[i] > nums[i + 1]

    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1

    assert my_sqrt(4) == 2
    assert my_sqrt(8) == 2
    assert my_sqrt(0) == 0
    assert my_sqrt(1) == 1
    print("09_bisect.py: OK")