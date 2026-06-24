"""字典树(Trie / 前缀树)

C++ 对照:
    - 类似 std::unordered_map<char, TrieNode*>,通常手写
    - 每个节点存 children 指针 + is_end 标志
    - 与 hash 相比:Trie 支持前缀查询、字典序遍历

典型 LeetCode 场景:
    - 前缀匹配 / 单词搜索(LC 208, 211, 212, 720)
    - 词替换 / 自动补全(LC 648, 14)
    - 位运算 Trie(LC 421, 1707)
"""

# ============================================================
# 一、API 速查表
# ============================================================
# 操作              | 方法                            | 复杂度
# ------------------|---------------------------------|----------
# 插入单词          | trie.insert(word)               | O(L)
# 精确搜索          | trie.search(word) -> bool       | O(L)
# 前缀搜索          | trie.startsWith(prefix) -> bool | O(L)
# 判断是否有该前缀  | trie.has_prefix(prefix)         | O(L)
# L = 单词长度


# ============================================================
# 二、常用操作代码片段
# ============================================================

# ====== 1. 基础 Trie(用 dict 作 children) ======
class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children: dict = {}
        self.is_end: bool = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._find(prefix) is not None

    def has_prefix(self, prefix: str) -> bool:
        """等价 startsWith"""
        return self.startsWith(prefix)

    def _find(self, s: str):
        node = self.root
        for c in s:
            if c not in node.children:
                return None
            node = node.children[c]
        return node


# ====== 2. 用数组作 children(小写字母场景) ======
class TrieArray:
    """仅支持 a-z,空间 O(26n) 紧凑版"""

    def __init__(self):
        self.children = []
        self.is_end = []
        self._new_node()

    def _new_node(self):
        self.children.append([0] * 26)         # 子节点下标,0 表示不存在
        self.is_end.append(False)
        return len(self.children) - 1

    def insert(self, word: str) -> None:
        node = 0
        for c in word:
            idx = ord(c) - ord("a")
            if self.children[node][idx] == 0:
                self.children[node][idx] = self._new_node()
            node = self.children[node][idx]
        self.is_end[node] = True

    def search(self, word: str) -> bool:
        node = 0
        for c in word:
            idx = ord(c) - ord("a")
            if self.children[node][idx] == 0:
                return False
            node = self.children[node][idx]
        return self.is_end[node]

    def startsWith(self, prefix: str) -> bool:
        node = 0
        for c in prefix:
            idx = ord(c) - ord("a")
            if self.children[node][idx] == 0:
                return False
            node = self.children[node][idx]
        return True


# ====== 3. 带单词删除的 Trie ======
def trie_delete(node: TrieNode, word: str, depth: int = 0) -> bool:
    """递归删除;返回 True 表示该节点可被删除"""
    if depth == len(word):
        if not node.is_end:
            return False
        node.is_end = False
        return len(node.children) == 0        # 没有孩子即可删除
    c = word[depth]
    if c not in node.children:
        return False
    child = node.children[c]
    can_delete = trie_delete(child, word, depth + 1)
    if can_delete:
        del node.children[c]
        return not node.is_end and len(node.children) == 0
    return False


# ====== 4. 收集所有以某前缀开头的单词(DFS) ======
def collect_words(trie: Trie, prefix: str) -> list[str]:
    """返回 trie 中所有以 prefix 开头的完整单词"""
    node = trie._find(prefix)
    if node is None:
        return []

    res = []
    def dfs(n: TrieNode, path: str):
        if n.is_end:
            res.append(path)
        for c, child in n.children.items():
            dfs(child, path + c)
    dfs(node, prefix)
    return res


# ============================================================
# 三、典型 LeetCode 场景
# ============================================================

# 场景 1:实现 Trie(LC 208)
class TriePrefixTree(Trie):
    """LeetCode 208 标准接口"""
    pass


# 场景 2:添加与搜索单词(LC 211)— 含 . 通配符
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            node = node.children.setdefault(c, TrieNode())
        node.is_end = True

    def search(self, word: str) -> bool:
        return self._dfs(self.root, word, 0)

    def _dfs(self, node: TrieNode, word: str, i: int) -> bool:
        if i == len(word):
            return node.is_end
        c = word[i]
        if c == ".":
            for child in node.children.values():
                if self._dfs(child, word, i + 1):
                    return True
            return False
        if c not in node.children:
            return False
        return self._dfs(node.children[c], word, i + 1)


# 场景 3:词典中最长的单词(LC 720)— 逐字构建 + 排序
def longest_word(words: list[str]) -> str:
    trie = Trie()
    for w in words:
        trie.insert(w)
    words.sort()                              # 字典序,保证答案最小
    best = ""
    for w in words:
        # 必须每个前缀都是合法单词
        ok = all(trie.search(w[:i]) for i in range(1, len(w) + 1))
        if ok and len(w) > len(best):
            best = w
    return best


# 场景 4:单词替换(LC 648)— 用最短前缀替换
def replace_words(dictionary: list[str], sentence: str) -> str:
    trie = Trie()
    for root in dictionary:
        trie.insert(root)
    words = sentence.split()
    for i, w in enumerate(words):
        node = trie.root
        for j, c in enumerate(w):
            if c not in node.children:
                break
            node = node.children[c]
            if node.is_end:                   # 找到最短根
                words[i] = w[:j + 1]
                break
    return " ".join(words)


# 场景 5:单词搜索 II(LC 212)— Trie + 回溯
def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    if not board or not board[0]:
        return []
    trie = Trie()
    for w in words:
        trie.insert(w)

    rows, cols = len(board), len(board[0])
    res = set()
    matched_node = "#"                        # 用 is_end 标志

    def dfs(r: int, c: int, node: TrieNode, path: str):
        ch = board[r][c]
        if ch not in node.children:
            return
        child = node.children[ch]
        new_path = path + ch
        if child.is_end:
            res.add(new_path)
        # 标记访问(同一位字母只能在一个路径中出现一次)
        board[r][c] = "#"
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, child, new_path)
        board[r][c] = ch                      # 恢复

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root, "")
    return list(res)


# 场景 6:数组中两个数的最大异或值(LC 421)— 位运算 Trie
def find_maximum_xor(nums: list[int]) -> int:
    """位运算 Trie:用二进制位建树,寻找最大异或"""
    if not nums:
        return 0

    # 取最大位
    HIGH_BIT = max(nums).bit_length() - 1

    class BitNode:
        __slots__ = ("children",)

        def __init__(self):
            self.children = [None, None]      # children[0], children[1]

    root = BitNode()
    for x in nums:
        node = root
        for k in range(HIGH_BIT, -1, -1):
            bit = (x >> k) & 1
            if node.children[bit] is None:
                node.children[bit] = BitNode()
            node = node.children[bit]

    # 寻找最大异或
    best = 0
    for x in nums:
        node = root
        xor = 0
        for k in range(HIGH_BIT, -1, -1):
            bit = (x >> k) & 1
            # 优先走相反位(bit ^ 1)
            preferred = 1 - bit
            if node.children[preferred] is not None:
                xor = (xor << 1) | 1
                node = node.children[preferred]
            else:
                xor = xor << 1
                node = node.children[bit]
        best = max(best, xor)
    return best


if __name__ == "__main__":
    # 基础
    trie = Trie()
    for w in ["apple", "app", "apricot", "banana"]:
        trie.insert(w)
    assert trie.search("apple") is True
    assert trie.search("app") is True
    assert trie.search("ap") is False
    assert trie.startsWith("ap") is True
    assert trie.startsWith("bana") is True
    assert trie.startsWith("cat") is False

    # 场景 1
    t = TriePrefixTree()
    t.insert("apple")
    assert t.search("apple") is True
    assert t.search("app") is False
    assert t.startsWith("app") is True
    t.insert("app")
    assert t.search("app") is True

    # 场景 2
    wd = WordDictionary()
    wd.addWord("bad")
    wd.addWord("dad")
    wd.addWord("mad")
    assert wd.search("pad") is False
    assert wd.search("bad") is True
    assert wd.search(".ad") is True
    assert wd.search("b..") is True

    # 场景 3
    assert longest_word(["w", "wo", "wor", "worl", "world"]) == "world"
    assert longest_word(["a", "banana", "app", "appl", "ap", "apply", "apple"]) == "apple"

    # 场景 4
    assert replace_words(["cat", "bat", "rat"],
                         "the cattle was rattled by the battery") == \
        "the cat was rat by the bat"

    # 场景 5
    board = [
        ["o", "a", "a", "n"],
        ["e", "t", "a", "e"],
        ["i", "h", "k", "r"],
        ["i", "f", "l", "v"],
    ]
    words = ["oath", "pea", "eat", "rain"]
    out = sorted(find_words(board, words))
    assert out == ["eat", "oath"]

    # 场景 6
    assert find_maximum_xor([3, 10, 5, 25, 2, 8]) == 28
    assert find_maximum_xor([0]) == 0
    assert find_maximum_xor([1, 2, 3]) == 3

    print("14_trie.py: OK")
