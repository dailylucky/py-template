"""array.array — 紧凑型数值数组(了解即可)

C++ 对照:
    - 对应 C++ std::vector<数值类型>(如 vector<int>),但更节省内存
    - 与 list 的区别:array 只能存单一类型、数值更紧凑(类似 C 数组)

典型 LeetCode 场景:
    - LeetCode 几乎不用
    - 适合:需要存储大量同类型数值且内存敏感时
    - 真正追求性能时,LeetCode 题解常用 numpy 替代(但需要第三方库)
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作            | Python                          | 说明
# ----------------|---------------------------------|------
# 创建            | array.array(typecode, init)     | typecode 见下表
# 追加            | arr.append(x)                   | O(1)
# 扩展            | arr.extend(iter)               | O(k)
# 下标访问        | arr[i]                          | O(1)
# 切片            | arr[l:r]                        | O(k)  返回 array
# 长度            | len(arr)                        | O(1)
# 弹出            | arr.pop()                       | O(1)
# 插入            | arr.insert(i, x)                | O(n)
# 反转            | arr.reverse()                   | O(n)
# 转 list         | arr.tolist()                    | O(n)
# 转 bytes        | arr.tobytes()                   | O(n)

# typecode 类型码:
# 'b' signed char     'B' unsigned char
# 'h' signed short    'H' unsigned short
# 'i' signed int      'I' unsigned int
# 'l' signed long     'L' unsigned long
# 'q' signed long long 'Q' unsigned long long
# 'f' float           'd' double


# ============================================================
# 二、常用操作代码片段
# ============================================================

import array

# ----- 1. 初始化 -----
arr = array.array("i", [1, 2, 3])          # 有符号 int
arr = array.array("d", [1.0, 2.0, 3.0])    # double
arr = array.array("i", range(10))          # 从 range
arr = array.array("i")                      # 空 array

# 空 array 之后追加
arr = array.array("i")
for i in range(5):
    arr.append(i)

# ----- 2. 与 list 对比 -----
import sys
lst = [1, 2, 3, 4, 5]
arr = array.array("i", [1, 2, 3, 4, 5])

sys.getsizeof(lst)                           # 列表有对象指针开销,每元素 28+ 字节
sys.getsizeof(arr)                           # array 紧凑存储,约 4 字节/元素(int)

# 类型限制
# arr.append(3.14)                          # TypeError:必须与 typecode 一致
# arr.append("hello")                       # TypeError

# ----- 3. CRUD -----
arr = array.array("i", [1, 2, 3, 4, 5])
arr.append(6)                                # array('i', [1, 2, 3, 4, 5, 6])
arr.insert(0, 0)                             # array('i', [0, 1, 2, 3, 4, 5, 6])
arr.pop()                                    # 6
arr.remove(3)                                # 移除首个 3
del arr[0]                                   # array('i', [1, 2, 4, 5])

# ----- 4. 转回 list / bytes -----
arr = array.array("i", [1, 2, 3])
lst = arr.tolist()                           # [1, 2, 3]
b = arr.tobytes()                            # b'\x01\x00\x00\x00\x02\x00\x00\x00\x03\x00\x00\x00'

# ----- 5. 切片 -----
arr = array.array("i", range(10))
arr[2:5]                                     # array('i', [2, 3, 4])
arr[::-1]                                    # 反转,array('i', [9, 8, ..., 0])

# ----- 6. 与 numpy 对比(了解即可) -----
# array.array 优点:标准库,无需安装
# numpy 优点:向量化运算极快,多维数组方便
# 刷 LeetCode 时如果数据量极大、需要数值计算,可考虑 numpy,但通常不必要


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:读取大量整数的输入(节省内存)
def read_ints_efficient(n: int) -> array.array:
    """在需要一次读入大量 int 时,用 array 比 list 略省内存"""
    arr = array.array("i")
    for x in range(n):
        arr.append(x)
    return arr


# 场景 2:把二进制数据当紧凑字节流处理
def bytes_to_signed_ints(data: bytes) -> array.array:
    return array.array("i", data)


# 场景 3:与 list 性能对比示例(纯测速,不在 LeetCode 中常用)
def sum_demo(n: int) -> int:
    import time
    lst = list(range(n))
    arr = array.array("i", range(n))

    t0 = time.perf_counter()
    s = sum(lst)
    t_list = time.perf_counter() - t0

    t0 = time.perf_counter()
    s = sum(arr)
    t_arr = time.perf_counter() - t0

    # 在大多数情况下 list 反而略快(因为 list 缓存局部性更好)
    # array 的真正优势在内存占用,不在速度
    print(f"n={n}: list={t_list*1000:.2f}ms, array={t_arr*1000:.2f}ms")
    return s


if __name__ == "__main__":
    # 自测
    arr = array.array("i", [1, 2, 3, 4, 5])
    assert arr.tolist() == [1, 2, 3, 4, 5]
    assert arr[0] == 1
    assert arr[-1] == 5

    arr2 = array.array("i")
    arr2.append(10)
    arr2.append(20)
    assert len(arr2) == 2

    assert bytes_to_signed_ints(b"\x01\x00\x00\x00").tolist() == [1]

    # 性能 demo(不强制要求,只演示)
    sum_demo(100_000)

    print("11_array.py: OK")