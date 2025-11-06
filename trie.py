class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_word = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_word

    def _remove(self, node, word, depth):
        if depth == len(word):
            if not node.is_word:
                return False
            node.is_word = False
            return len(node.children) == 0
        ch = word[depth]
        if ch not in node.children:
            return False
        should_delete_child = self._remove(node.children[ch], word, depth+1)
        if should_delete_child:
            del node.children[ch]
            return (not node.is_word) and len(node.children) == 0
        return False

    def remove(self, word):
        return self._remove(self.root, word, 0)

    def autocomplete(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        results = []
        def dfs(nd, path):
            if nd.is_word:
                results.append(''.join(path))
            for c, child in nd.children.items():
                path.append(c)
                dfs(child, path)
                path.pop()
        dfs(node, list(prefix))
        return results


if __name__ == '__main__':
    t = Trie()
    for w in ['hello', 'hell', 'heaven', 'heavy']:
        t.insert(w)
    print('search hell:', t.search('hell'))
    print('autocomplete he:', t.autocomplete('he'))
    t.remove('heavy')
    print('autocomplete he after remove heavy:', t.autocomplete('he'))
