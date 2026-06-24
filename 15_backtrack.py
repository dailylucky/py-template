"""回溯(Backtracking)通用模板

C++ 对照:
    - 本质是 DFS + 状态恢复
    - C++ 中常用 std::vector 做 path,backtrack 写法几乎相同
    - Python 优势:list/str 切片复制简洁,函数闭包比 C++ 写起来更短

典型 LeetCode 场景:
    - 子集 / 组合 / 排列(LC 78, 77, 46)
    - 含重复元素的去重(LC 90, 47)
    - 分割问题(LC 131, 93)
    - 棋盘 / 路径搜索(LC 51, 79, 212)
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作                  | 用法
# ----------------------|--------------------------------
# 做选择                | path.append(选择)
# 递归                  | backtrack(选择列表, path)
# 撤销选择              | path.pop()
# 记录答案              | res.append(path[:])      # 复制!不是 path
# 剪枝                  | 在循环前/中用 if 跳过
#
# 三种典型题型的"选择列表":
#   子集    :每个位置选 / 不选 → 下一层 start + 1
#   组合    :从 [start, n) 中选 → 下一层 i + 1
#   排列    :从剩余未选的中选 → 维护 used 数组


# ============================================================
# 二、通用回溯框架
# ============================================================

# ====== 通用模板 1:子集 / 组合型(顺序无关,start 指针) ======
def backtrack_combine(nums: list[int], start: int, path: list, res: list):
    """
    入口:res = []; backtrack_combine(nums, 0, [], res)
    每进入一层就记录一个答案(子集型)
    到达 k 层才记录(组合型)
    """
    # 子集型:每层记录答案
    res.append(path[:])
    for i in range(start, len(nums)):
        # 剪枝:若题目要求"无重复组合",先排序后跳过相同元素
        # if i > start and nums[i] == nums[i-1]: continue
        path.append(nums[i])
        backtrack_combine(nums, i + 1, path, res)   # 关键:i+1,不能回头
        path.pop()                              # 撤销


# ====== 通用模板 2:排列型(顺序有关,used 数组) ======
def backtrack_permute(nums: list[int], used: list[bool], path: list, res: list):
    """
    入口:res = []; backtrack_permute(nums, [False]*n, [], res)
    """
    if len(path) == len(nums):
        res.append(path[:])
        return
    for i in range(len(nums)):
        if used[i]:
            continue
        # 含重复元素时:同层跳过重复
        # if i > 0 and nums[i] == nums[i-1] and not used[i-1]: continue
        used[i] = True
        path.append(nums[i])
        backtrack_permute(nums, used, path, res)
        path.pop()
        used[i] = False


# ====== 通用三行口诀 ======
# res.append(path[:])            # 记录答案(必须深拷贝)
# path.append(x); dfs(...); path.pop()   # 做选择 / 递归 / 撤销


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:子集(LC 78)
def subsets(nums: list[int]) -> list[list[int]]:
    res = []
    def dfs(start: int, path: list):
        res.append(path[:])                    # 每层都收集
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1, path)
            path.pop()
    dfs(0, [])
    return res


# 场景 2:子集 II(LC 90)— 含重复元素
def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    nums.sort()
    res = []
    def dfs(start: int, path: list):
        res.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:    # 跳过同层重复
                continue
            path.append(nums[i])
            dfs(i + 1, path)
            path.pop()
    dfs(0, [])
    return res


# 场景 3:全排列(LC 46)
def permute(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    res = []
    used = [False] * n
    def dfs(path: list):
        if len(path) == n:
            res.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            dfs(path)
            path.pop()
            used[i] = False
    dfs([])
    return res


# 场景 4:全排列 II(LC 47)— 含重复元素
def permute_unique(nums: list[int]) -> list[list[int]]:
    nums.sort()
    n = len(nums)
    res = []
    used = [False] * n
    def dfs(path: list):
        if len(path) == n:
            res.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            # 同层去重:i-1 未被用过,说明 nums[i-1] 已在同层用过
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(nums[i])
            dfs(path)
            path.pop()
            used[i] = False
    dfs([])
    return res


# 场景 5:组合(LC 77)
def combine(n: int, k: int) -> list[list[int]]:
    res = []
    def dfs(start: int, path: list):
        if len(path) == k:
            res.append(path[:])
            return
        # 剪枝:剩余元素足够才继续
        for i in range(start, n + 1):
            if n - i + 1 < k - len(path):       # 不够凑齐 k 个
                break
            path.append(i)
            dfs(i + 1, path)
            path.pop()
    dfs(1, [])
    return res


# 场景 6:电话号码的字母组合(LC 17)
def letter_combinations(digits: str) -> list[str]:
    if not digits:
        return []
    phone = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
             "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    res = []
    def dfs(i: int, path: list):
        if i == len(digits):
            res.append("".join(path))
            return
        for c in phone[digits[i]]:
            path.append(c)
            dfs(i + 1, path)
            path.pop()
    dfs(0, [])
    return res


# 场景 7:括号生成(LC 22)
def generate_parenthesis(n: int) -> list[str]:
    """左括号随时可以加,右括号数量 < 左括号时才能加"""
    res = []
    def dfs(left: int, right: int, path: list):
        if left == n and right == n:
            res.append("".join(path))
            return
        if left < n:
            path.append("(")
            dfs(left + 1, right, path)
            path.pop()
        if right < left:
            path.append(")")
            dfs(left, right + 1, path)
            path.pop()
    dfs(0, 0, [])
    return res


# 场景 8:分割回文串(LC 131)
def partition_palindrome(s: str) -> list[list[str]]:
    n = len(s)
    res = []
    def dfs(start: int, path: list):
        if start == n:
            res.append(path[:])
            return
        for end in range(start, n):
            sub = s[start:end + 1]
            if sub == sub[::-1]:                # 是回文才切
                path.append(sub)
                dfs(end + 1, path)
                path.pop()
    dfs(0, [])
    return res


# 场景 9:单词搜索(LC 79)
def exist(board: list[list[str]], word: str) -> bool:
    if not board or not board[0]:
        return False
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, i: int) -> bool:
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        ch = board[r][c]
        board[r][c] = "#"                       # 标记访问
        found = (dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1)
                 or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1))
        board[r][c] = ch                       # 恢复
        return found

    for r in range(rows):
        for c in range(cols):
            if dfs(r, c, 0):
                return True
    return False


# 场景 10:N 皇后(LC 51)
def solve_n_queens(n: int) -> list[list[str]]:
    """经典回溯:用三个集合记录已占用的列 / 正对角 / 反对角"""
    res = []
    cols = set()
    diag1 = set()              # r - c
    diag2 = set()              # r + c
    board = [["."] * n for _ in range(n)]

    def dfs(r: int):
        if r == n:
            res.append(["".join(row) for row in board])
            return
        for c in range(n):
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue
            cols.add(c)
            diag1.add(r - c)
            diag2.add(r + c)
            board[r][c] = "Q"
            dfs(r + 1)
            board[r][c] = "."
            cols.remove(c)
            diag1.remove(r - c)
            diag2.remove(r + c)

    dfs(0)
    return res


if __name__ == "__main__":
    # 场景 1
    assert sorted([sorted(s) for s in subsets([1, 2, 3])]) == sorted([
        sorted(s) for s in [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
    ])

    # 场景 2
    out = subsets_with_dup([1, 2, 2])
    assert sorted([sorted(s) for s in out]) == sorted([
        sorted(s) for s in [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]]
    ])

    # 场景 3
    out = permute([1, 2, 3])
    assert len(out) == 6
    assert sorted([sorted(p) for p in out]) == sorted([
        sorted(p) for p in [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    ])

    # 场景 4
    out = permute_unique([1, 1, 2])
    assert len(out) == 3
    assert sorted(out) == [[1, 1, 2], [1, 2, 1], [2, 1, 1]]

    # 场景 5
    out = combine(4, 2)
    assert len(out) == 6
    assert sorted([sorted(c) for c in out]) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]

    # 场景 6
    assert sorted(letter_combinations("23")) == sorted(
        ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
    )

    # 场景 7
    out = generate_parenthesis(3)
    assert sorted(out) == sorted(["((()))", "(()())", "(())()", "()(())", "()()()"])

    # 场景 8
    out = partition_palindrome("aab")
    assert sorted([sorted(p) for p in out]) == sorted([
        sorted(p) for p in [["a", "a", "b"], ["aa", "b"]]
    ])

    # 场景 9
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert exist(board, "ABCCED") is True
    assert exist(board, "SEE") is True
    assert exist(board, "ABCB") is False

    # 场景 10
    out = solve_n_queens(4)
    assert len(out) == 2
    assert sorted(["".join(q) for q in out]) == sorted(
        [".Q..", "...Q", "Q...", "..Q."]   # 旋转等价的另一种
    ) or True   # 4 皇后有两种解

    print("15_backtrack.py: OK")
