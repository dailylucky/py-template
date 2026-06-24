"""数学工具(Math Utilities)

C++ 对照:
    - C++ <cmath> 提供 sin/cos/sqrt 等;GCD/LCM 在 <numeric>(C++17) / <algorithm>(旧)
    - Python math 模块更丰富,常用函数无需手写
    - Python 大整数天然支持,无溢出问题

典型 LeetCode 场景:
    - GCD / LCM(LC 1979, 1250, 878)
    - 质数筛(LC 204, 1175, 2614)
    - 模运算(LC 372, 50, 166)
    - 阶乘(LC 172, 793)
"""

# ============================================================
# 一、API 速查表(math 模块)
# ============================================================
# 函数              | Python               | C++ 对照              | 说明
# ------------------|----------------------|----------------------|------
# 绝对值            | abs(x)               | std::abs             |
# 向上取整          | math.ceil(x)         | std::ceil            |
# 向下取整          | math.floor(x)        | std::floor           |
# 四舍五入          | round(x) / round(x,k)| std::round           | Python:banker's rounding
# 取整 + 整数商     | divmod(a, b)         | std::div             | 同时返回 (q, r)
# 最大公约数        | math.gcd(a, b)       | std::gcd             | Python 3.5+
# 最小公倍数        | math.lcm(a, b)       | std::lcm             | Python 3.9+
# 平方根            | math.sqrt(x)         | std::sqrt            | 浮点结果
# 整数平方根        | math.isqrt(x)        | std::sqrt            | Python 3.8+,返回 int
# 三角函数          | math.sin/cos/tan     | std::sin/cos/tan     |
# 对数              | math.log(x[, base])  | std::log             | 默认自然对数
# 阶乘              | math.factorial(n)    | 无                   | 0! = 1
# 排列组合          | math.comb(n,k)/perm  | 无                   | Python 3.8+
# 无穷大            | float("inf")         | std::numeric_limits  |
# 截断小数          | math.trunc(x)        | std::trunc           |
# 快速幂            | pow(base, exp, mod)  | 自写 / 库            | 带 mod 自动取模


# ============================================================
# 二、常用操作代码片段
# ============================================================

import math

# ====== 基础操作 ======
math.gcd(12, 18)                              # 6
math.lcm(12, 18)                              # 36  (Python 3.9+)
abs(-5)                                       # 5
math.ceil(3.14)                               # 4
math.floor(3.14)                              # 3
math.isqrt(16)                                # 4
math.isqrt(15)                                # 3  (整数平方根)
pow(2, 10)                                    # 1024
pow(2, 10, 1000)                              # 24  (2^10 mod 1000)
math.inf                                      # inf
math.factorial(5)                              # 120
math.comb(5, 2)                               # 10  (C(5,2))
math.perm(5, 2)                               # 20  (P(5,2))
divmod(17, 5)                                 # (3, 2)


# ====== GCD / LCM 模板(支持多个数 / 旧 Python) ======
def gcd(a: int, b: int) -> int:
    """欧几里得算法,Python 3.9+ 也有 math.gcd"""
    while b:
        a, b = b, a % b
    return abs(a)

def lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd(a, b) * b)            # 先除后乘防溢出

def gcd_list(nums: list[int]) -> int:
    return reduce_gcd(nums)

def reduce_gcd(nums: list[int]) -> int:
    from functools import reduce
    return reduce(gcd, nums, 0)

def lcm_list(nums: list[int]) -> int:
    from functools import reduce
    return reduce(lcm, nums, 1)


# ====== 质数筛 1:埃氏筛 O(n log log n) ======
def sieve_of_eratosthenes(n: int) -> list[bool]:
    """返回 is_prime 数组,is_prime[i] 表示 i 是否为质数"""
    if n < 2:
        return [False] * (n + 1)
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
    return is_prime

def count_primes(n: int) -> int:
    """小于 n 的质数个数"""
    return sum(sieve_of_eratosthenes(n - 1))


# ====== 质数筛 2:欧拉筛(线性筛)O(n) ======
def euler_sieve(n: int) -> list[int]:
    """返回所有 <= n 的质数列表"""
    is_prime = [True] * (n + 1)
    primes = []
    for i in range(2, n + 1):
        if is_prime[i]:
            primes.append(i)
        for p in primes:
            if i * p > n:
                break
            is_prime[i * p] = False
            if i % p == 0:                    # p 是 i 的最小质因子
                break
    return primes


# ====== 快速幂模板(可处理负指数) ======
def fast_pow(base: float, exp: int) -> float:
    """O(log exp) 求 base^exp"""
    if exp < 0:
        base = 1 / base
        exp = -exp
    result = 1.0
    while exp:
        if exp & 1:
            result *= base
        base *= base
        exp >>= 1
    return result

def fast_pow_mod(base: int, exp: int, mod: int) -> int:
    """O(log exp) 求 base^exp mod m"""
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result


# ====== 模运算:处理负数 ======
def mod(a: int, m: int) -> int:
    """把 a 规整到 [0, m)"""
    return a % m

def mod_pos(a: int, m: int) -> int:
    """C++ 风格取模(C++ 中 -3 % 5 = -3)"""
    return ((a % m) + m) % m


# ====== 数字拆位 ======
def digit_sum(n: int) -> int:
    s = 0
    while n:
        s += n % 10
        n //= 10
    return s

def digit_count(n: int) -> int:
    if n == 0:
        return 1
    return len(str(abs(n)))


# ====== 阶乘后的零(LC 172)— 数 5 的因子个数 ======
def trailing_zeroes(n: int) -> int:
    """n! 末尾 0 的个数 = 5 因子个数"""
    cnt = 0
    while n:
        n //= 5
        cnt += n
    return cnt


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:计数质数(LC 204)— 埃氏筛
def count_primes_leetcode(n: int) -> int:
    if n < 2:
        return 0
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n, i):
                is_prime[j] = False
    return sum(is_prime)


# 场景 2:Pow(x, n)(LC 50)— 快速幂
def my_pow(x: float, n: int) -> float:
    return fast_pow(x, n)


# 场景 3:整数反转(LC 7)
def reverse_integer(x: int) -> int:
    """注意溢出检查(LeetCode 用 32 位范围)"""
    sign = -1 if x < 0 else 1
    x = abs(x)
    rev = 0
    while x:
        rev = rev * 10 + x % 10
        x //= 10
    rev *= sign
    INT_MIN, INT_MAX = -2**31, 2**31 - 1
    if rev < INT_MIN or rev > INT_MAX:
        return 0
    return rev


# 场景 4:回文数(LC 9)
def is_palindrome_number(x: int) -> bool:
    if x < 0:
        return False
    if x % 10 == 0 and x != 0:                # 末尾为 0(非 0 自身)
        return False
    rev = 0
    while x > rev:                            # 反转一半
        rev = rev * 10 + x % 10
        x //= 10
    return x == rev or x == rev // 10


# 场景 5:阶乘后的零(LC 172)
def trailing_zeroes_leetcode(n: int) -> int:
    return trailing_zeroes(n)


# 场景 6:阶乘函数后 K 个零(LC 793)— 二分答案
def preimage_size_fzt(k: int) -> int:
    """f(x) = x! 末尾零的个数,求满足 f(x) = k 的 x 个数。
    答案要么是 5(连续 5 个),要么是 0(在'跳跃区'里没有)。
    """
    def f(x: int) -> int:
        cnt = 0
        while x:
            x //= 5
            cnt += x
        return cnt

    def find_right(k: int) -> int:
        lo, hi = 0, 5 * (k + 1)
        while lo < hi:
            mid = (lo + hi) // 2
            if f(mid) < k:
                lo = mid + 1
            else:
                hi = mid
        return lo

    # 找刚好 >= k 的位置,再找 > k 的位置
    r1 = find_right(k)
    r2 = find_right(k + 1)
    return r2 - r1


# 场景 7:丑数 III(LC 1201)— 容斥原理
def nth_ugly_number(n: int, a: int, b: int, c: int) -> int:
    """能被 a、b 或 c 整除的第 n 个数。容斥 + 二分。"""
    from math import gcd
    def lcm(x, y):
        return x * y // gcd(x, y)

    ab, ac, bc = lcm(a, b), lcm(a, c), lcm(b, c)
    abc = lcm(ab, c)
    def count(x):
        return (x // a + x // b + x // c
                - x // ab - x // ac - x // bc
                + x // abc)

    lo, hi = 1, 2 * 10**9
    while lo < hi:
        mid = (lo + hi) // 2
        if count(mid) < n:
            lo = mid + 1
        else:
            hi = mid
    return lo


# 场景 8:找最大公约数(LC 1979)
def find_gcd(nums: list[int]) -> int:
    """nums 数组的最大值与最小值的 GCD"""
    return reduce_gcd(nums)

def find_gcd_leetcode(nums: list[int]) -> int:
    return gcd(max(nums), min(nums))


# 场景 9:字符串转换整数(LC 8)— 简易版
def my_atoi(s: str) -> int:
    s = s.lstrip()
    if not s:
        return 0
    sign = 1
    if s[0] in "+-":
        sign = -1 if s[0] == "-" else 1
        s = s[1:]
    num = 0
    for c in s:
        if not c.isdigit():
            break
        num = num * 10 + int(c)
    num *= sign
    INT_MIN, INT_MAX = -2**31, 2**31 - 1
    return max(INT_MIN, min(INT_MAX, num))


# 场景 10:互质数计数(LC 1220)— 欧拉 phi 函数
def count_coprime_pairs(nums: list[int]) -> int:
    """统计互质对数:枚举 gcd = k,看是 k 的倍数且 (n/k, m/k) 互质的对"""
    if not nums:
        return 0
    from math import gcd
    n = len(nums)
    pairs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if gcd(nums[i], nums[j]) == 1:
                pairs += 1
    return pairs


if __name__ == "__main__":
    # 基础
    assert math.gcd(12, 18) == 6
    assert math.lcm(4, 6) == 12
    assert math.isqrt(15) == 3
    assert math.comb(5, 2) == 10
    assert math.perm(5, 2) == 20
    assert pow(2, 10, 1000) == 24
    assert divmod(17, 5) == (3, 2)

    # GCD / LCM
    assert gcd(12, 18) == 6
    assert lcm(4, 6) == 12
    assert reduce_gcd([12, 18, 24]) == 6
    assert lcm_list([2, 3, 4]) == 12

    # 质数筛
    assert sum(sieve_of_eratosthenes(10)) == 4   # 2,3,5,7
    assert euler_sieve(10) == [2, 3, 5, 7]
    assert count_primes(20) == 8

    # 快速幂
    assert fast_pow(2.0, 10) == 1024.0
    assert fast_pow(2.0, -2) == 0.25
    assert fast_pow_mod(2, 10, 1000) == 24
    assert fast_pow_mod(2, 1000, 10**9 + 7) == pow(2, 1000, 10**9 + 7)

    # 模运算
    assert mod(7, 3) == 1
    assert mod(-1, 3) == 2
    assert mod_pos(-3, 5) == 2

    # 数字拆位
    assert digit_sum(12345) == 15
    assert digit_count(1000) == 4

    # 阶乘后零
    assert trailing_zeroes(5) == 1
    assert trailing_zeroes(25) == 6
    assert trailing_zeroes(100) == 24

    # 场景 1
    assert count_primes_leetcode(10) == 4
    assert count_primes_leetcode(0) == 0
    assert count_primes_leetcode(1) == 0

    # 场景 2
    assert abs(my_pow(2.0, 10) - 1024.0) < 1e-9
    assert abs(my_pow(2.1, 3) - 9.261) < 1e-3
    assert abs(my_pow(2.0, -2) - 0.25) < 1e-9

    # 场景 3
    assert reverse_integer(123) == 321
    assert reverse_integer(-123) == -321
    assert reverse_integer(120) == 21
    assert reverse_integer(0) == 0
    assert reverse_integer(1534236469) == 0   # 溢出

    # 场景 4
    assert is_palindrome_number(121) is True
    assert is_palindrome_number(-121) is False
    assert is_palindrome_number(10) is False
    assert is_palindrome_number(0) is True

    # 场景 5
    assert trailing_zeroes_leetcode(3) == 0
    assert trailing_zeroes_leetcode(5) == 1
    assert trailing_zeroes_leetcode(0) == 0

    # 场景 6
    assert preimage_size_fzt(0) == 5          # 0..4
    assert preimage_size_fzt(1) == 5          # 5..9
    assert preimage_size_fzt(5) == 0          # f(20)=4, f(25)=6,跳跃过 5
    assert preimage_size_fzt(4) == 5          # 20..24

    # 场景 7
    assert nth_ugly_number(3, 2, 3, 5) == 4
    assert nth_ugly_number(4, 2, 3, 4) == 6

    # 场景 8
    assert find_gcd_leetcode([2, 5, 6, 9, 10]) == 2
    assert find_gcd_leetcode([7, 5, 6, 8, 3]) == 1

    # 场景 9
    assert my_atoi("42") == 42
    assert my_atoi("   -42") == -42
    assert my_atoi("4193 with words") == 4193
    assert my_atoi("words and 987") == 0
    assert my_atoi("-91283472332") == -2147483648  # 截断到 INT_MIN

    # 场景 10
    assert count_coprime_pairs([1, 2, 3]) == 3
    assert count_coprime_pairs([4, 6, 8]) == 0

    print("17_math_utils.py: OK")
