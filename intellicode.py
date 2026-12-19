from pathlib import Path


#Directory Traversal and Storage
def traverse_dir(path, root):
    for p in path.iterdir():
        n = dir_tree(p.name)
        root.children.append(n)
        if p.is_dir():
            traverse_dir(p, n)


#Tree Traversal
def dir_tree_print(root, dir_level):
    if root is None:
        return
    if(dir_level >= 1):
        if(dir_level > 1):
            print("|", end="")
        print("       " * (dir_level -1), end="")
        print("|------", end="")
    print(root.data)
    if root.children:
        dir_level += 1
    for child in root.children:
        dir_tree_print(child, dir_level)


#Directory Tree Creation Class
class dir_tree():
    def __init__(self, data):
        self.data = data
        self.children = []


#User I/P
path = Path(input("Enter the path : "))


#Root Node creation
root = dir_tree(path.name)

dir_level = 0

#FunctionCalling
traverse_dir(path, root)
dir_tree_print(root, dir_level)
