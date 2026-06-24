"""动态规划模式(DP Patterns)

C++ 对照:
    - 思路完全相同,只是 Python 没有 vector/array 静态类型
    - Python 创建 dp 数组:[0] * (n + 1) / [[0] * m for _ in range(n)]
    - Python 浮点初始化:[float('inf')] * (n + 1) 模拟 INT_MAX

典型 LeetCode 场景:
    - LIS(LC 300) / 0/1 背包(LC 416, 494)/ 完全背包(LC 322, 518)
    - 区间 DP(LC 5, 516)/ 状态压缩(LC 464, 698)
    - 打家劫舍(LC 198, 213)/ 买卖股票(LC 121, 122, 123, 188, 309)
    - 编辑距离(LC 72)/ 不同路径(LC 62, 63)/ 爬楼梯(LC 70)

DP 五步法(每题都走一遍):
    1. 状态定义
    2. 转移方程
    3. 初始化(边界)
    4. 遍历顺序
    5. 返回值
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 模式              | 状态定义                              | 转移方程
# ------------------|--------------------------------------|--------------------------
# LIS               | dp[i] = 以 nums[i] 结尾的 LIS 长度   | dp[i] = max(dp[j] + 1)
# 0/1 背包          | dp[i] = 容量 i 时的最大价值          | dp[i] = max(dp[i], dp[i-w]+v)
# 完全背包          | dp[i] = 容量 i 时的最大价值(可重用)  | dp[i] = max(dp[i], dp[i-w]+v)
# 区间 DP           | dp[i][j] = [i,j] 区间内的最优解      | 枚举分割点 k
# 状态压缩          | dp[mask] = 状态 mask 下的解          | 枚举子集 mask'
# 买卖股票          | dp[i][k][s] = 第 i 天、k 次交易、    | s: 持有/未持有
#                   | 状态 s 下的最大利润                  |
# 编辑距离          | dp[i][j] = w1[:i] 变 w2[:j] 最少操作 | 增/删/改
# 不同路径          | dp[i][j] = 到 (i,j) 的路径数          | dp[i-1][j] + dp[i][j-1]


# ============================================================
# 二、模式 + 模板
# ============================================================

# ====== 模式 1:LIS(最长递增子序列) ======
def lis_binary_search(nums: list[int]) -> int:
    """O(n log n) 耐心算法:维护 tails[i] = 长度为 i+1 的 LIS 最小尾值"""
    tails = []
    for x in nums:
        lo, hi = 0, len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        if lo == len(tails):
            tails.append(x)
        else:
            tails[lo] = x
    return len(tails)


# ====== 模式 2:0/1 背包 ======
def knapsack_01(weights: list[int], values: list[int], W: int) -> int:
    """一维 DP 写法:逆序遍历 weight"""
    dp = [0] * (W + 1)
    n = len(weights)
    for i in range(n):
        for w in range(W, weights[i] - 1, -1):    # 逆序,保证每个物品只用一次
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[W]


# ====== 模式 3:完全背包(每个物品无限用) ======
def knapsack_complete(weights: list[int], values: list[int], W: int) -> int:
    """一维 DP 写法:正序遍历 weight"""
    dp = [0] * (W + 1)
    n = len(weights)
    for i in range(n):
        for w in range(weights[i], W + 1):        # 正序,可重复用
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[W]


# ====== 模式 4:区间 DP 模板(矩阵链乘 / 回文) ======
def interval_dp(s: str) -> int:
    """最长回文子序列:dp[i][j] = s[i..j] 内最长回文子序列长度"""
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    for length in range(2, n + 1):               # 区间长度
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j - 1] + 2 if length > 2 else 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1]


# ====== 模式 5:状态压缩 DP(Traveling Salesman) ======
def tsp_dp(dist: list[list[int]]) -> int:
    """dp[mask][i] = 已访问 mask、最后停在 i 的最短路径"""
    n = len(dist)
    dp = [[float('inf')] * n for _ in range(1 << n)]
    dp[1][0] = 0                                # 从 0 出发
    for mask in range(1 << n):
        for u in range(n):
            if not (mask & (1 << u)) or dp[mask][u] == float('inf'):
                continue
            for v in range(n):
                if mask & (1 << v):
                    continue
                new_mask = mask | (1 << v)
                dp[new_mask][v] = min(dp[new_mask][v], dp[mask][u] + dist[u][v])
    full = (1 << n) - 1
    return min(dp[full][i] + dist[i][0] for i in range(n))


# ====== 模式 6:打家劫舍(LC 198) ======
def rob(nums: list[int]) -> int:
    """dp[i] = 到第 i 家的最大盗窃金额"""
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])
    for i in range(2, len(nums)):
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
    return dp[-1]


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:最长递增子序列(LC 300)— O(n log n) 耐心算法
def length_of_lis(nums: list[int]) -> int:
    return lis_binary_search(nums)


# 场景 2:分割等和子集(LC 416)— 0/1 背包变形
def can_partition(nums: list[int]) -> bool:
    s = sum(nums)
    if s % 2:
        return False
    target = s // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for w in range(target, x - 1, -1):
            if dp[w - x]:
                dp[w] = True
    return dp[target]


# 场景 3:零钱兑换(LC 322)— 完全背包,求最少硬币数
def coin_change(coins: list[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for c in coins:
        for w in range(c, amount + 1):
            if dp[w - c] + 1 < dp[w]:
                dp[w] = dp[w - c] + 1
    return dp[amount] if dp[amount] != float('inf') else -1


# 场景 4:零钱兑换 II(LC 518)— 完全背包,求组合数
def change(amount: int, coins: list[int]) -> int:
    """求组成 amount 的组合数(顺序无关)"""
    dp = [0] * (amount + 1)
    dp[0] = 1
    for c in coins:                              # 外层遍历物品 → 组合(顺序无关)
        for w in range(c, amount + 1):
            dp[w] += dp[w - c]
    return dp[amount]


# 场景 5:目标和(LC 494)— 0/1 背包
def find_target_sum_ways(nums: list[int], target: int) -> int:
    """把 + 或 - 赋给 nums,求和为 target 的方案数"""
    s = sum(nums)
    if abs(target) > s or (s + target) % 2:
        return 0
    p = (s + target) // 2
    dp = [0] * (p + 1)
    dp[0] = 1
    for x in nums:
        for w in range(p, x - 1, -1):
            dp[w] += dp[w - x]
    return dp[p]


# 场景 6:最长回文子序列(LC 516)— 区间 DP
def longest_palindrome_subseq(s: str) -> int:
    return interval_dp(s)


# 场景 7:最长公共子序列(LC 1143)— 二维 DP
def longest_common_subsequence(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


# 场景 8:编辑距离(LC 72)— 二维 DP
def min_distance(word1: str, word2: str) -> int:
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],        # 删除 word1[i-1]
                    dp[i][j - 1],        # 插入 word2[j-1]
                    dp[i - 1][j - 1],    # 替换
                )
    return dp[m][n]


# 场景 9:不同路径(LC 62)
def unique_paths(m: int, n: int) -> int:
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]


# 场景 10:不同路径 II(LC 63)— 带障碍物
def unique_paths_with_obstacles(obstacle_grid: list[list[int]]) -> int:
    if not obstacle_grid or not obstacle_grid[0]:
        return 0
    m, n = len(obstacle_grid), len(obstacle_grid[0])
    if obstacle_grid[0][0] == 1:
        return 0
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1
    for i in range(m):
        for j in range(n):
            if obstacle_grid[i][j] == 1:
                dp[i][j] = 0
                continue
            if i > 0:
                dp[i][j] += dp[i - 1][j]
            if j > 0:
                dp[i][j] += dp[i][j - 1]
    return dp[m - 1][n - 1]


# 场景 11:打家劫舍 II(LC 213)— 环形
def rob_ii(nums: list[int]) -> int:
    """第一家和最后一家不能同时偷"""
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return max(nums)

    def helper(arr):
        prev2, prev1 = 0, 0
        for x in arr:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1

    return max(helper(nums[:-1]), helper(nums[1:]))


# 场景 12:买卖股票的最佳时机(LC 121)— 一次交易
def max_profit_1(prices: list[int]) -> int:
    """一次交易:记录历史最低 + 当前最大利润"""
    min_price = float('inf')
    max_profit = 0
    for p in prices:
        if p < min_price:
            min_price = p
        elif p - min_price > max_profit:
            max_profit = p - min_price
    return max_profit


# 场景 13:买卖股票 II(LC 122)— 无限次交易
def max_profit_2(prices: list[int]) -> int:
    """无限次交易:所有上涨累加"""
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit


# 场景 14:买卖股票 III(LC 123)— 最多 2 次交易
def max_profit_3(prices: list[int]) -> int:
    """4 个状态:第一次持/未持、第二次持/未持"""
    buy1 = sell1 = buy2 = sell2 = float('-inf')
    sell2 = 0
    for p in prices:
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1 + p)
        buy2 = max(buy2, sell1 - p)
        sell2 = max(sell2, buy2 + p)
    return sell2


# 场景 15:单词拆分(LC 139)— 序列型 DP
def word_break(s: str, word_dict: list[str]) -> bool:
    """dp[i] = s[:i] 能否被拆成字典里的单词"""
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


# 场景 16:最长回文子串(LC 5)— 区间 DP
def longest_palindrome_substr(s: str) -> str:
    n = len(s)
    if n < 2:
        return s
    dp = [[False] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = True
    start, max_len = 0, 1
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                if length == 2:
                    dp[i][j] = True
                else:
                    dp[i][j] = dp[i + 1][j - 1]
            if dp[i][j] and length > max_len:
                start = i
                max_len = length
    return s[start:start + max_len]


# 场景 17:最长有效括号(LC 32)— 栈或 DP
def longest_valid_parentheses(s: str) -> int:
    """dp[i] = 以 s[i-1] 结尾的最长有效括号长度"""
    n = len(s)
    dp = [0] * (n + 1)
    for i in range(2, n + 1):
        if s[i - 1] == ")":
            if s[i - 2] == "(":
                dp[i] = dp[i - 2] + 2
            elif i - dp[i - 1] - 1 >= 0 and s[i - dp[i - 1] - 2] == "(":
                dp[i] = dp[i - 1] + 2 + dp[i - dp[i - 1] - 2]
    return max(dp)


# 场景 18:三角形最小路径和(LC 120)— 自底向上 DP
def minimum_total(triangle: list[list[int]]) -> int:
    n = len(triangle)
    dp = triangle[-1][:]                         # 复制最后一行
    for i in range(n - 2, -1, -1):
        for j in range(i + 1):
            dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])
    return dp[0]


# 场景 19:最小路径和(LC 64)— 网格 DP
def min_path_sum(grid: list[list[int]]) -> int:
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = grid[0][0]
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + grid[0][j]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])
    return dp[m - 1][n - 1]


# 场景 20:乘积最大子数组(LC 152)— 同时维护最大最小
def max_product(nums: list[int]) -> int:
    """负数会让 max/min 互换,所以要同时维护"""
    cur_max = cur_min = 1
    res = max(nums)
    for x in nums:
        if x < 0:
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(x, cur_max * x)
        cur_min = min(x, cur_min * x)
        res = max(res, cur_max)
    return res


if __name__ == "__main__":
    # 模式测试
    assert lis_binary_search([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert knapsack_01([1, 3, 4], [15, 20, 30], 4) == 35
    assert knapsack_complete([1, 3, 4], [15, 20, 30], 4) == 60
    assert interval_dp("bbbab") == 4
    assert rob([2, 7, 9, 3, 1]) == 12

    # 场景 1
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7, 7]) == 1

    # 场景 2
    assert can_partition([1, 5, 11, 5]) is True
    assert can_partition([1, 2, 3, 5]) is False

    # 场景 3
    assert coin_change([1, 5, 11, 25], 41) == 3   # 25+11+5
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0

    # 场景 4
    assert change(5, [1, 2, 5]) == 4
    assert change(3, [2]) == 0
    assert change(10, [10]) == 1

    # 场景 5
    assert find_target_sum_ways([1, 1, 1, 1, 1], 3) == 5
    assert find_target_sum_ways([1], 1) == 1
    assert find_target_sum_ways([1], 2) == 0

    # 场景 6
    assert longest_palindrome_subseq("bbbab") == 4
    assert longest_palindrome_subseq("cbbd") == 2

    # 场景 7
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0

    # 场景 8
    assert min_distance("horse", "ros") == 3
    assert min_distance("intention", "execution") == 5
    assert min_distance("", "abc") == 3

    # 场景 9
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3

    # 场景 10
    grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    assert unique_paths_with_obstacles(grid) == 2
    assert unique_paths_with_obstacles([[0, 1], [0, 0]]) == 1

    # 场景 11
    assert rob_ii([2, 3, 2]) == 3
    assert rob_ii([1, 2, 3, 1]) == 4
    assert rob_ii([1, 2, 3]) == 3

    # 场景 12
    assert max_profit_1([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit_1([7, 6, 4, 3, 1]) == 0

    # 场景 13
    assert max_profit_2([7, 1, 5, 3, 6, 4]) == 7
    assert max_profit_2([1, 2, 3, 4, 5]) == 4
    assert max_profit_2([7, 6, 4, 3, 1]) == 0

    # 场景 14
    assert max_profit_3([3, 3, 5, 0, 0, 3, 1, 4]) == 6
    assert max_profit_3([1, 2, 3, 4, 5]) == 4
    assert max_profit_3([7, 6, 4, 3, 1]) == 0

    # 场景 15
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False

    # 场景 16
    assert longest_palindrome_substr("babad") in ("bab", "aba")
    assert longest_palindrome_substr("cbbd") == "bb"
    assert longest_palindrome_substr("a") == "a"
    assert longest_palindrome_substr("") == ""

    # 场景 17
    assert longest_valid_parentheses("(()") == 2
    assert longest_valid_parentheses(")()())") == 4
    assert longest_valid_parentheses("") == 0

    # 场景 18
    assert minimum_total([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11
    assert minimum_total([[-10]]) == -10

    # 场景 19
    grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
    assert min_path_sum(grid) == 7

    # 场景 20
    assert max_product([2, 3, -2, 4]) == 6
    assert max_product([-2, 0, -1]) == 0
    assert max_product([-2, 3, -4]) == 24

    print("18_dp_patterns.py: OK")
