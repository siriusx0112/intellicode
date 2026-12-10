from pathlib import Path

def traverse_dir(path, l):
    print(path.stem)
    for i in path.iterdir():
        l.append(i.name)
        if i.is_dir():
            nl = []
            traverse_dir(i, nl)
            l.append(nl)


path = Path(input("Enter the path: "))
l = []
traverse_dir(path, l)
for item in l:
    print(f"* {item}")