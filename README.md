# INTELLICODE
* File Directory Structure Visualizer _[Current Focus]_
* Codebase Analyzer
* Dependeny Analyzer

## DATE: 14/12/2026

### Problem_01
* The list returned is in _"Alphabetical order"_
### Solution
* Conventional
* Accept the default file system ordering
### Implemrntation
* No changes needed

### Problem_02
* Needs to represent heirarchical file-directory relationship
* List does not support proper heirarchical data representation
### Solution
* TREE data structure
* Instead of list tree should be used for data storage
* Represent directories as parent nodes and their contents as child nodes. 
### Implemnetation
*  Simple tree implementation using class```DirTree:``` having ```self.data``` and ```self.children``` list for each ```node```
* Creating root node using ```root = DirTree(path.name)```
* Traversing Directory using ```path.iter_dir()``` in ```traverse_dir()``` func.
* Appending the path as child node in tree.
* Checking if sub-directory using ```.is_dir()```.
* If sub directory, recursively call ```traverse_dir()``` function.
* Otherwise moves ahead with next item.
