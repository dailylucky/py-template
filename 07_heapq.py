"""heapq — 小顶堆(优先队列)

C++ 对照:
    - 对应 C++ std::priority_queue<T>(默认大顶堆)
    - 关键区别:heapq 是小顶堆,C++ priority_queue 默认大顶堆
    - 想用大顶堆:把 -x 入堆

典型 LeetCode 场景:
    - TopK 频率问题
    - 第 K 大 / 第 K 小元素
    - 合并 K 个有序链表
    - Dijkstra 最短路径
    - 丑数、滑动窗口中位数(对顶堆)
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作                       | Python                              | C++ 对照                          | 复杂度
# ---------------------------|-------------------------------------|-----------------------------------|--------
# 线性建堆                   | heapq.heapify(arr)                  | make_heap                         | O(n)
# 推入元素                   | heapq.heappush(heap, x)             | pq.push(x)                        | O(log n)
# 弹出最小                   | heapq.heappop(heap) -> x            | pq.top()+pop()(C++ 是大顶)        | O(log n)
# 查看最小(不弹)            | heap[0]                             | pq.top()                          | O(1)
# 推入并弹出(更高效)         | heapq.heappushpop(heap, x)          | 无直接对应                        | O(log n)
# 替换堆顶                   | heapq.heapreplace(heap, x)          | 无直接对应                        | O(log n)
# 合并多个堆                 | heapq.merge(*iters)                 | 无直接对应                        | O(n)
# 取最小 k 个                | heapq.nsmallest(k, arr)             | partial_sort                      | O(n log k)
# 取最大 k 个                | heapq.nlargest(k, arr)              | partial_sort(greater)             | O(n log k)


# ============================================================
# 二、常用操作代码片段
# ============================================================

import heapq

# ----- 1. 初始化 -----
heap = []                                   # 空堆(实际是 list)
heapq.heapify([3, 1, 4, 1, 5, 9, 2, 6])     # 堆化: O(n),不会排序,只保证堆序
# 堆化后 heap[0] 是最小值,但其他元素无序

# ----- 2. 推入 / 弹出 -----
heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappush(heap, 4)
heap[0]                          # 1  (最小值)
heapq.heappop(heap)              # 1, 弹出最小
heapq.heappop(heap)              # 3

# 推入 + 弹出(一步完成,比先 push 再 pop 略高效)
heap = [2, 5]
heapq.heappushpop(heap, 1)       # 弹出 1 (push 后 1 是新的最小), heap -> [2, 5]
heapq.heapreplace(heap, 10)      # 弹出 2 换上 10, heap -> [5, 10]

# ----- 3. 大顶堆技巧 -----
# 方式 1:取负
max_heap = []
heapq.heappush(max_heap, -3)
heapq.heappush(max_heap, -1)
heapq.heappush(max_heap, -4)
-heapq.heappop(max_heap)         # 4  (原 -4)

# 方式 2:用 tuple,主键取负(便于同时处理值与下标等附加信息)
heap = []
heapq.heappush(heap, (-3, "c"))
heapq.heappush(heap, (-1, "a"))
heapq.heappush(heap, (-4, "b"))
heapq.heappop(heap)              # (-4, 'b')  Python tuple 按字典序比较

# ----- 4. 自定义比较 — 用包装类实现 __lt__ -----
# heapq 不支持 key= 参数。只能通过让元素的 __lt__ 返回正确结果
class MaxHeapItem:
    __slots__ = ("val",)

    def __init__(self, val: int):
        self.val = val

    def __lt__(self, other):
        return self.val > other.val   # 反向:让 "小" 实际是 "大"

heap = []
heapq.heappush(heap, MaxHeapItem(3))
heapq.heappush(heap, MaxHeapItem(1))
heapq.heappop(heap).val            # 3  (最大)


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:第 K 大元素(LC 215)— 三种写法
def find_kth_largest_sort(nums: list[int], k: int) -> int:
    """写法 1:排序(最直观,O(n log n))"""
    nums.sort(reverse=True)
    return nums[k - 1]


def find_kth_largest_nlargest(nums: list[int], k: int) -> int:
    """写法 2:nlargest,O(n log k)"""
    return heapq.nlargest(k, nums)[-1]


def find_kth_largest_heap(nums: list[int], k: int) -> int:
    """写法 3:维护大小为 k 的小顶堆"""
    heap = nums[:k]
    heapq.heapify(heap)
    for x in nums[k:]:
        if x > heap[0]:
            heapq.heapreplace(heap, x)
    return heap[0]


# 场景 2:前 K 个高频元素(LC 347)— Counter + 堆 O(n log k)
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    from collections import Counter
    cnt = Counter(nums)
    return [num for num, _ in cnt.most_common(k)]


# 场景 3:合并 K 个升序链表(LC 23)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


def merge_k_sorted_lists(lists: list[ListNode]) -> ListNode:
    heap = []
    for i, head in enumerate(lists):
        if head:
            heapq.heappush(heap, (head.val, i, head))   # 用下标 i 避免 ListNode 不可比
    dummy = ListNode()
    cur = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        cur.next = node
        cur = cur.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


# 场景 4:丑数(LC 264)— 堆 + 去重
def nth_ugly_number(n: int) -> int:
    """因子只含 2/3/5 的数,1 是第 1 个"""
    factors = [2, 3, 5]
    seen = {1}
    heap = [1]
    for _ in range(n):
        x = heapq.heappop(heap)
        for f in factors:
            nxt = x * f
            if nxt not in seen:
                seen.add(nxt)
                heapq.heappush(heap, nxt)
    return x


# 场景 5:Dijkstra 模板(LC 743 网络延迟时间)
def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    """times = [u, v, w]  u -> v 耗时 w"""
    import collections
    graph = collections.defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))

    dist = {node: float("inf") for node in range(1, n + 1)}
    dist[k] = 0
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    ans = max(dist.values())
    return ans if ans != float("inf") else -1


if __name__ == "__main__":
    assert find_kth_largest_sort([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest_nlargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest_heap([3, 2, 1, 5, 6, 4], 2) == 5

    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]

    def build_list(values):
        dummy = ListNode()
        cur = dummy
        for v in values:
            cur.next = ListNode(v)
            cur = cur.next
        return dummy.next

    def to_list(node):
        out = []
        while node:
            out.append(node.val)
            node = node.next
        return out

    l1 = build_list([1, 4, 5])
    l2 = build_list([1, 3, 4])
    l3 = build_list([2, 6])
    assert to_list(merge_k_sorted_lists([l1, l2, l3])) == [1, 1, 2, 3, 4, 4, 5, 6]

    assert nth_ugly_number(10) == 12

    assert network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2
    assert network_delay_time([[1, 2, 1]], 2, 1) == 1
    print("07_heapq.py: OK")