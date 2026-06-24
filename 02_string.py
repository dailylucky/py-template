"""str — Python 的不可变字符串

C++ 对照:
    - 对应 C++ std::string
    - 关键区别:Python str 完全不可变,任何"修改"都生成新对象
    - 因此涉及字符修改的代码,通常先 list(s) 再 ''.join(...)

典型 LeetCode 场景:
    - 回文判断、子串、子序列
    - 字符计数(配合 Counter 或固定大小数组)
    - 字符串匹配、转换
"""

# ============================================================
# 一、API 速查表(复杂度)
# ============================================================
# 操作              | Python                          | C++ 对照                  | 时间复杂度
# ------------------|---------------------------------|---------------------------|----------
# 拼接              | s1 + s2  /  ''.join(list)       | s1 + s2                   | O(n)
# 重复              | s * n                           | string(n, c)              | O(n)
# 长度              | len(s)                          | s.size()                  | O(1)
# 下标访问          | s[i]                            | s[i]                      | O(1)
# 切片              | s[l:r:step]                     | s.substr(pos, len)        | O(k)
# 包含子串          | sub in s                        | s.find(sub)!=npos        | O(n*m)
# 替换              | s.replace(old, new, count)      | s.replace(...)            | O(n)
# 切分              | s.split(sep)                    | 无标准对应                | O(n)
# 拼接可迭代对象    | sep.join(iterable)              | 无标准对应                | O(n)
# 去空白            | s.strip() / lstrip / rstrip     | 无标准对应                | O(n)
# 大小写转换        | s.lower() / s.upper()           | transform / tolower       | O(n)
# 查找子串          | s.find(sub) -> int or -1        | s.find(sub)               | O(n*m)
# 计数              | s.count(sub)                    | 无标准对应                | O(n*m)
# 前缀/后缀         | s.startswith(pre) / endswith    | s.rfind/pre compare       | O(n)
# 字符判断          | s.isdigit/isalpha/isalnum       | isdigit / isalpha         | O(n)


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ----- 1. 不可变性带来的坑 -----
s = "hello"
# s[0] = "H"        # ❌ TypeError: 'str' does not support item assignment
s = "H" + s[1:]      # 创建新字符串
chars = list(s)       # 转 list 才能改
chars[0] = "H"
s = "".join(chars)

# ----- 2. 初始化与基本操作 -----
s = "hello world"
len(s)                # 11
s[0]                  # 'h'
s[-1]                 # 'd'
s[1:4]                # 'ell'
s[::-1]               # 'dlrow olleh'  (反转)
s * 3                 # 'hello worldhello worldhello world'

# ----- 3. 常用方法 -----
s = "  Hello, World!  "
s.strip()             # 'Hello, World!'  去两端空白
s.lstrip()            # 'Hello, World!  '
s.lower()             # '  hello, world!  '
s.upper()             # '  HELLO, WORLD!  '
s.capitalize()        # '  hello, world!  ' -> '  hello, world!  ' (只对首字符且首字符后全小写)
s.title()             # '  Hello, World!  '
s.swapcase()          # '  hELLO, wORLD!  '

# 切分与拼接
"a,b,c".split(",")            # ['a', 'b', 'c']
"a b  c".split()              # ['a', 'b', 'c']   默认按空白切(连续空白视为一个)
"a,b,,c".split(",")           # ['a', 'b', '', 'c']
",".join(["a", "b", "c"])     # 'a,b,c'
"".join(["h", "e", "l", "l", "o"])  # 'hello'   ⚠️ 字符拼接推荐写法

# 查找与计数
"hello".find("ll")            # 2   (找不到返回 -1)
"hello".index("ll")           # 2   (找不到抛 ValueError)
"hello".count("l")            # 2
"hello".startswith("he")      # True
"hello".endswith("lo")        # True
"abc123".isdigit()            # False
"123".isdigit()               # True
"abc".isalpha()               # True
"abc123".isalnum()            # True

# 替换
"hello".replace("l", "L")           # 'heLLo'
"hello".replace("l", "L", 1)        # 'heLlo'  只替换 1 次

# 字符与整数互转
ord("A")                       # 65
chr(65)                        # 'A'
ord("a") - ord("a")            # 0 (字符转 0-25 索引常用)
# 判断字符类型
c = "5"
c.isdigit()                    # True
c.isalpha()                    # False

# ----- 4. 字符串与列表互转 -----
s = "abcde"
chars = list(s)                # ['a', 'b', 'c', 'd', 'e']  (Python 不支持 s.split(""),要用 list())
back = "".join(chars)           # 'abcde'

# 按字符分割单词
words = "the quick brown fox".split()  # ['the', 'quick', 'brown', 'fox']

# ----- 5. 字符串格式化 -----
name, age = "Tom", 18
s = f"My name is {name}, age {age}"           # f-string(推荐,Python 3.6+)
s = "My name is {}, age {}".format(name, age) # format
s = "My name is %s, age %d" % (name, age)     # % 格式化(老式)
# 保留 2 位小数
pi = 3.14159
f"{pi:.2f}"                                   # '3.14'
# 宽度对齐
f"{'left':<10}|{'right':>10}|{'center':^10}"  # 'left      |     right|  center  '


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:回文判断(LC 125)— O(n)
def is_palindrome(s: str) -> bool:
    """只考虑字母数字字符,忽略大小写"""
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


# 场景 2:最长回文子串(LC 5)— 中心扩展 O(n²)
def longest_palindrome(s: str) -> str:
    def expand(left: int, right: int) -> int:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1  # 长度

    start, end = 0, 0
    for i in range(len(s)):
        len1 = expand(i, i)       # 奇数长度
        len2 = expand(i, i + 1)   # 偶数长度
        max_len = max(len1, len2)
        if max_len > end - start:
            start = i - (max_len - 1) // 2
            end = i + max_len // 2
    return s[start:end + 1]


# 场景 3:字符串中的第一个唯一字符(LC 387)— Counter
def first_uniq_char(s: str) -> int:
    from collections import Counter
    cnt = Counter(s)
    for i, c in enumerate(s):
        if cnt[c] == 1:
            return i
    return -1


# 场景 4:最长公共前缀(LC 14)— 纵向扫描
def longest_common_prefix(strs: list[str]) -> str:
    if not strs:
        return ""
    for i in range(len(strs[0])):
        c = strs[0][i]
        for s in strs[1:]:
            if i >= len(s) or s[i] != c:
                return strs[0][:i]
    return strs[0]


# 场景 5:Z 字形变换(LC 6)— 用 list 模拟行缓冲
def convert_zigzag(s: str, num_rows: int) -> str:
    if num_rows <= 1 or num_rows >= len(s):
        return s
    rows = [""] * num_rows
    cur, step = 0, 1
    for c in s:
        rows[cur] += c
        if cur == 0:
            step = 1
        elif cur == num_rows - 1:
            step = -1
        cur += step
    return "".join(rows)


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert longest_palindrome("babad") in ("bab", "aba")
    assert first_uniq_char("leetcode") == 0
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert convert_zigzag("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"
    print("02_string.py: OK")