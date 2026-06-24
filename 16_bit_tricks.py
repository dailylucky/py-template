"""位运算技巧(Bit Manipulation)

C++ 对照:
    - C++ 整型固定 32/64 位,Python 整数无限位
    - Python 用 ~ 取反 ≠ C++:Python 中 ~n = -n-1
    - 模拟 32 位溢出:用 n & 0xFFFFFFFF 截断

典型 LeetCode 场景:
    - 异或找唯一(LC 136, 137, 260)
    - 计数 / 判断 2 的幂(LC 191, 231, 338)
    - 位运算加法(LC 371, 29)
    - 状态压缩(LC 78, 464, 698)
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作          | Python         | C++         | 说明
# -------------|----------------|-------------|------
# 按位与        | a & b          | a & b       | 两位都为 1 才 1
# 按位或        | a | b          | a | b       | 任一为 1 即 1
# 按位异或      | a ^ b          | a ^ b       | 不同为 1(无进位加法)
# 按位取反      | ~a             | ~a          | Python:~a = -a-1(不是按位反转)
# 左移          | a << k         | a << k      | 等价 a * 2^k
# 右移          | a >> k         | a >> k      | 等价 a // 2^k(算术右移)
# 无符号右移    | (a >> k) & M   | (uint)a>>k  | Python 没有 >>>,需手动 & 掩码

# ⚠️ Python 整数无限位,易踩的坑:
# ~5     = -6              (C++ 中是 ...11111010)
# 1 << 31 = 2147483648     (C++ 中是 -2147483648,会溢出)
# 1 << 64 = 18446744073709551616(不会溢出,自动扩成 long)


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ====== 基础操作演示 ======
a, b = 0b1100, 0b1010
a & b                # 0b1000 = 8
a | b                # 0b1110 = 14
a ^ b                # 0b0110 = 6
~a                   # -13  (注意:不是 0b0011)
a << 2               # 0b110000 = 48
a >> 2               # 0b0011 = 3


# ====== 32 位截断掩码(模拟 C++ 的 int) ======
MASK_32 = 0xFFFFFFFF
def to_uint32(n):
    return n & MASK_32

# 例如:LC 190(颠倒二进制位)
def reverse_bits(n: int) -> int:
    """颠倒 32 位无符号整数的二进制位"""
    res = 0
    for k in range(32):
        res = (res << 1) | ((n >> k) & 1)
    return res


# ====== 常用技巧 1:n & (n-1) 去掉最低位的 1 ======
def clear_lowest_bit(n: int) -> int:
    return n & (n - 1)

def popcount(n: int) -> int:
    """O(1) 1 的个数:while n: n &= n-1; cnt += 1"""
    cnt = 0
    while n:
        n &= n - 1
        cnt += 1
    return cnt


# ====== 常用技巧 2:lowbit 取最低位的 1 ======
def lowbit(n: int) -> int:
    return n & -n            # n & (~n + 1) 的简化


# ====== 常用技巧 3:异或性质 ======
# a ^ a = 0
# 0 ^ a = a
# a ^ b ^ a = b
def find_unique(nums: list[int]) -> int:
    """数组中只有一个数出现奇数次,其他偶数次 → 全部异或"""
    res = 0
    for x in nums:
        res ^= x
    return res


# ====== 常用技巧 4:取第 k 位 ======
def get_kth_bit(n: int, k: int) -> int:
    return (n >> k) & 1


# ====== 常用技巧 5:判断 2 的幂 ======
def is_power_of_two(n: int) -> bool:
    """n > 0 且 n & (n-1) == 0"""
    return n > 0 and (n & (n - 1)) == 0


# ====== 常用技巧 6:奇偶判断 ======
def is_odd(n: int) -> bool:
    return n & 1 == 1


# ====== 常用技巧 7:交换两数(不用临时变量) ======
def swap(a: int, b: int) -> tuple:
    a ^= b
    b ^= a
    a ^= b
    return a, b


# ====== 常用技巧 8:生成子集(位掩码) ======
def subsets_bitmask(nums: list[int]) -> list[list[int]]:
    n = len(nums)
    res = []
    for mask in range(1 << n):                # 2^n 个子集
        cur = [nums[i] for i in range(n) if (mask >> i) & 1]
        res.append(cur)
    return res


# ====== 常用技巧 9:大整数模拟 32 位溢出加法(LC 371) ======
def add_no_plus(a: int, b: int) -> int:
    """a + b,不用 +"""
    MASK = 0xFFFFFFFF
    MAX_INT = 0x7FFFFFFF
    while b:
        carry = ((a & b) << 1) & MASK
        a = (a ^ b) & MASK
        b = carry
    # Python 需手动处理符号位
    return a if a <= MAX_INT else ~(a ^ MASK)


# ====== 常用技巧 10:位运算计算绝对值(分支) ======
def bit_abs(n: int) -> int:
    mask = n >> 31                            # 0 或 -1
    return (n ^ mask) - mask                  # n>=0 时 mask=0;否则 ~n+1


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:只出现一次的数字(LC 136)— 异或
def single_number(nums: list[int]) -> int:
    res = 0
    for x in nums:
        res ^= x
    return res


# 场景 2:位 1 的个数(LC 191)— n & (n-1)
def hamming_weight(n: int) -> int:
    cnt = 0
    while n:
        n &= n - 1
        cnt += 1
    return cnt


# 场景 3:2 的幂(LC 231)
def is_power_of_two_leetcode(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


# 场景 4:比特位计数(LC 338)— 0~n 每个数的 1 个数
def count_bits(n: int) -> list[int]:
    """DP 思路:dp[i] = dp[i & (i-1)] + 1,等价 popcount 累加"""
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i & (i - 1)] + 1
    return dp


# 场景 5:两整数之和(LC 371)
def get_sum(a: int, b: int) -> int:
    return add_no_plus(a, b)


# 场景 6:颠倒二进制位(LC 190)
def reverse_bits_leetcode(n: int) -> int:
    return reverse_bits(n)


# 场景 7:缺失的数字(LC 268)
def missing_number(nums: list[int]) -> int:
    """nums 是 0~n 的 n 个数,缺一个"""
    n = len(nums)
    res = n                                   # 初始为 n
    for i, x in enumerate(nums):
        res ^= i ^ x
    return res


# 场景 8:子集(LC 78)— 位掩码版
def subsets_bitmask_leetcode(nums: list[int]) -> list[list[int]]:
    return subsets_bitmask(nums)


# 场景 9:数字范围按位与(LC 201)— 找公共前缀
def range_bitwise_and(left: int, right: int) -> int:
    """left..right 区间内所有数按位与 = left 和 right 的二进制公共前缀"""
    shift = 0
    while left < right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift


# 场景 10:汉明距离(LC 461)— 异或后 popcount
def hamming_distance(x: int, y: int) -> int:
    return popcount(x ^ y)


# 场景 11:整数替换(LC 397)— 偶数 /2,奇数 +1 或 -1,看谁更小
def integer_replacement(n: int) -> int:
    """奇数时倾向于 -1(去掉更多 1),只有最后 2 位为 11 时 +1 更优"""
    cnt = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        elif n == 3 or n & 3 == 1:            # n%4 == 3 但 n != 3
            n -= 1
        else:
            n += 1
        cnt += 1
    return cnt


if __name__ == "__main__":
    # 基础技巧
    assert clear_lowest_bit(0b1010) == 0b1000 == 8
    assert lowbit(0b1010) == 0b0010 == 2
    assert popcount(0b1011) == 3
    assert find_unique([1, 2, 3, 2, 1]) == 3
    assert is_power_of_two(16) is True
    assert is_power_of_two(0) is False
    assert is_power_of_two(-4) is False
    assert is_odd(7) is True
    assert is_odd(8) is False
    assert swap(3, 5) == (5, 3)
    assert bit_abs(-7) == 7
    assert bit_abs(0) == 0
    assert to_uint32(-1) == 0xFFFFFFFF
    assert to_uint32(0xFFFFFFFF + 1) == 0
    assert get_kth_bit(0b11010, 2) == 0
    assert get_kth_bit(0b11010, 3) == 1

    # 场景 1
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4

    # 场景 2
    assert hamming_weight(0b1011) == 3
    assert hamming_weight(128) == 1

    # 场景 3
    assert is_power_of_two_leetcode(1) is True
    assert is_power_of_two_leetcode(16) is True
    assert is_power_of_two_leetcode(3) is False

    # 场景 4
    assert count_bits(2) == [0, 1, 1]
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]

    # 场景 5
    assert get_sum(1, 2) == 3
    assert get_sum(-1, 1) == 0
    assert get_sum(0, 0) == 0

    # 场景 6
    assert reverse_bits_leetcode(0b00000010100101000001111010011100) == 964176192

    # 场景 7
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8

    # 场景 8
    out = subsets_bitmask_leetcode([1, 2, 3])
    assert len(out) == 8
    assert sorted([sorted(s) for s in out]) == sorted([
        sorted(s) for s in [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    ])

    # 场景 9
    assert range_bitwise_and(5, 7) == 4
    assert range_bitwise_and(0, 0) == 0
    assert range_bitwise_and(1, 3) == 0

    # 场景 10
    assert hamming_distance(1, 4) == 2
    assert hamming_distance(3, 1) == 1

    # 场景 11
    assert integer_replacement(8) == 3       # 8->4->2->1
    assert integer_replacement(7) == 4       # 7->8->4->2->1 (或 7->6->3->2->1)
    assert integer_replacement(4) == 2

    print("16_bit_tricks.py: OK")
