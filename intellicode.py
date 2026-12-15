from pathlib import Path
from collections import deque

#def traverse_dir(path, l):
#    print(path.stem)
#    for i in path.iterdir():
#        l.append(i.name)
#        if i.is_dir():
#            nl = []
#            traverse_dir(i, nl)
#            l.append(nl)


#path = Path(input("Enter the path: "))
#l = []
#traverse_dir(path, l)
#for item in l:
#    print(f"* {item}")

#Directory Traversal and Storage
def traverse_dir(path, root):
    for p in path.iterdir():
        n = Node(p.name)
        root.children.append(n)
        if p.is_dir():
            traverse_dir(p, n)

#Directory Tree Creation Class
class Node():
    def __init__(self, data):
        self.data = data
        self.children = []

#User I/P
path = Path(input("Enter the path : "))

#Root Node creation
root = Node(path.name)

#FunctionCalling
traverse_dir(path, root)
