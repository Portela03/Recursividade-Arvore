class Node:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


def bst_to_sorted_list(root):
    res = []
    def _in(n):
        if not n: return
        _in(n.left); res.append((n.key, n.value)); _in(n.right)
    _in(root)
    return res


def sorted_list_to_bst(arr):
    if not arr: return None
    mid = len(arr) // 2
    node = Node(arr[mid][0], arr[mid][1])
    node.left = sorted_list_to_bst(arr[:mid])
    node.right = sorted_list_to_bst(arr[mid+1:])
    return node


def merge_sorted(a, b):
    i = j = 0
    res = []
    while i < len(a) and j < len(b):
        if a[i][0] < b[j][0]:
            res.append(a[i]); i += 1
        elif a[i][0] > b[j][0]:
            res.append(b[j]); j += 1
        else:
            # if equal keys, prefer second tree's value
            res.append(b[j]); i += 1; j += 1
    res.extend(a[i:]); res.extend(b[j:])
    return res


def merge_bsts(root1, root2):
    a = bst_to_sorted_list(root1)
    b = bst_to_sorted_list(root2)
    merged = merge_sorted(a, b)
    return sorted_list_to_bst(merged)


if __name__ == '__main__':
    r1 = Node(1); r1.right = Node(3)
    r2 = Node(2); r2.left = Node(0)
    merged = merge_bsts(r1, r2)
    def inorder(n):
        return inorder(n.left) + [(n.key, n.value)] + inorder(n.right) if n else []
    print('Merged inorder:', inorder(merged))
