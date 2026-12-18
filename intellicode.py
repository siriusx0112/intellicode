from pathlib import Path


#Directory Traversal and Storage
def traverse_dir(path, root):
    for p in path.iterdir():
        n = Node(p.name)
        root.children.append(n)
        if p.is_dir():
            traverse_dir(p, n)


#Tree Traversal
def tree_traverse(root, count):
    if root is None:
        return
    print("---" * count, end="")
    print(root.data)
    if root.children:
        count += 1
    for c in root.children:
        tree_traverse(c, count)
    

#Directory Tree Creation Class
class Node():
    def __init__(self, data):
        self.data = data
        self.children = []


#User I/P
path = Path(input("Enter the path : "))


#Root Node creation
root = Node(path.name)

count = 0

#FunctionCalling
traverse_dir(path, root)
tree_traverse(root, count)
