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

def traverse_dir(path):
    prev = root = DirTree(path.name)
    print(root.data)
    for i in path.iterdir():
        DirTree(i.name)
        prev.children.append(DirTree(i.name))
        if i.is_dir():
            traverse_dir(i)
    return root  

class DirTree():
    def __init__(self, data):
        self.data = data
        self.children = []
        
path = Path(input("Enter the path : "))
root = traverse_dir(path)
