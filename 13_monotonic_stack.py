"""单调栈(Monotonic Stack)

C++ 对照:
    - 没有 STL 直接对应,通常手写 std::vector/stack
    - 核心:栈中元素保持单调(递增或递减),常用于"下一个更大/更小元素"
    - 时间复杂度 O(n):每个元素最多入栈出栈一次

典型 LeetCode 场景:
    - 下一个更大 / 更小元素(LC 496, 503, 739)
    - 柱状图最大矩形(LC 84, 85)
    - 接雨水(LC 42)
    - 贡献法(LC 907, 2104)
"""

# ============================================================
# 一、API 速查表(无独立 API,靠手写)
# ============================================================
# 模式              | 栈中保持      | 适用场景
# ------------------|---------------|------------------------
# 单调递增栈        | 栈底→栈顶递增 | 找下一个更小的元素
# 单调递减栈        | 栈底→栈顶递减 | 找下一个更大的元素
#
# 栈中存什么:
#   - 通常存下标(更灵活,可访问 nums[i] 算距离)
#   - 简单题可直接存值


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ====== 模板 1:下一个更大元素(单调递减栈,存下标) ======
def next_greater(nums):
    """返回每个位置下一个更大元素的值;不存在则为 -1"""
    n = len(nums)
    res = [-1] * n
    stack = []              # 存下标,对应值单调递减
    for i, x in enumerate(nums):
        # 当前元素 x 把栈顶 <= x 的位置弹出,这些位置的"下一个更大"就是 x
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            res[j] = x
        stack.append(i)
    return res

# ====== 模板 2:下一个更小元素(单调递增栈) ======
def next_smaller(nums):
    res = [-1] * n_placeholder
    n_placeholder = len(nums)
    res = [-1] * n_placeholder
    stack = []
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] > x:
            j = stack.pop()
            res[j] = x
        stack.append(i)
    return res

# ====== 模板 3:下一个更大元素的下标距离(LC 739) ======
def next_greater_distance(nums):
    n = len(nums)
    res = [0] * n
    stack = []
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            res[j] = i - j           # 距离 = 当前位置 - 弹出位置
        stack.append(i)
    return res

# ====== 模板 4:循环数组的下一个更大(LC 503)— 走两遍 ======
def next_greater_circular(nums):
    n = len(nums)
    res = [-1] * n
    stack = []
    for i in range(2 * n):           # 走两遍模拟循环
        x = nums[i % n]
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            if res[j] == -1:         # 只在第一次找到时记录
                res[j] = x
        stack.append(i % n)
    return res


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:每日温度(LC 739)— 下一个更高温度的距离
def daily_temperatures(temperatures: list[int]) -> list[int]:
    n = len(temperatures)
    res = [0] * n
    stack = []                                  # 单调递减栈,存下标
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j
        stack.append(i)
    return res


# 场景 2:下一个更大元素 I(LC 496)— 子集版,用 dict 存目标
def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    # 先在 nums2 中算出每个元素的下一个更大
    greater = {}
    stack = []
    for x in nums2:
        while stack and stack[-1] < x:
            smaller = stack.pop()
            greater[smaller] = x
        stack.append(x)
    return [greater.get(x, -1) for x in nums1]


# 场景 3:下一个更大元素 II(LC 503)— 循环数组
def next_greater_elements(nums: list[int]) -> list[int]:
    n = len(nums)
    res = [-1] * n
    stack = []
    for i in range(2 * n):
        x = nums[i % n]
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            if res[j] == -1:
                res[j] = x
        stack.append(i % n)
    return res


# 场景 4:柱状图中最大的矩形(LC 84)— 单调递增栈经典题
def largest_rectangle_area(heights: list[int]) -> int:
    """核心思想:枚举每根柱子作为最矮柱子时的最大宽度"""
    stack = []                  # 单调递增栈,存下标
    max_area = 0
    heights = [0] + heights + [0]   # 加哨兵,避免处理空栈
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            # 弹出后栈顶是左边界
            left = stack[-1] if stack else -1
            width = i - left - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area


# 场景 5:接雨水(LC 42)— 单调递减栈版
def trap_rain_water(height: list[int]) -> int:
    """单调递减栈:遇到更高的柱子就开始接水"""
    stack = []                  # 存下标,对应高度单调递减
    water = 0
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()
            if not stack:       # 没有左边界,无法接水
                break
            left = stack[-1]
            width = i - left - 1
            bounded_height = min(h, height[left]) - height[bottom]
            water += width * bounded_height
        stack.append(i)
    return water


# 场景 6:子数组的最小值之和(LC 907)— 贡献法 + 单调栈
def sum_subarray_mins(arr: list[int]) -> int:
    """每个 arr[i] 作为子数组最小值出现的次数 × arr[i],求和"""
    MOD = 10**9 + 7
    n = len(arr)
    # prev_less[i] = i 左侧最近的小于 arr[i] 的下标
    # next_less[i] = i 右侧最近的小于等于 arr[i] 的下标(避免重复计数)
    prev_less = [-1] * n
    next_less = [n] * n

    stack = []
    for i in range(n):
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        prev_less[i] = stack[-1] if stack else -1
        stack.append(i)

    stack.clear()
    for i in range(n - 1, -1, -1):
        while stack and arr[stack[-1]] >= arr[i]:
            stack.pop()
        next_less[i] = stack[-1] if stack else n
        stack.append(i)

    ans = 0
    for i in range(n):
        ans = (ans + arr[i] * (i - prev_less[i]) * (next_less[i] - i)) % MOD
    return ans


if __name__ == "__main__":
    # 模板小测
    assert next_greater([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_distance([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]

    # 场景 1
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]

    # 场景 2
    assert next_greater_element([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert next_greater_element([2, 4], [1, 2, 3, 4]) == [3, -1]

    # 场景 3
    assert next_greater_elements([1, 2, 1]) == [2, -1, 2]
    assert next_greater_elements([5, 4, 3, 2, 1]) == [-1, 5, 5, 5, 5]

    # 场景 4
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4

    # 场景 5
    assert trap_rain_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap_rain_water([4, 2, 0, 3, 2, 5]) == 9

    # 场景 6
    assert sum_subarray_mins([3, 1, 2, 4]) == 17
    assert sum_subarray_mins([11, 81, 94, 43, 3]) == 444

    print("13_monotonic_stack.py: OK")
