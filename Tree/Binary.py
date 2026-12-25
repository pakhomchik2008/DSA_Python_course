class BinaryTree:
    def __init__(self,size):
        self.customList = size*[None]
        self.lastUsedIndex = 0
        self.maxSize = size

    def insert(self, value):
        self.customList[self.lastUsedIndex]+1 = value
        self.customList+=1
        return 'value inserted'



newBT = BinaryTree(8)
newBT.insert('drinks')
print(newBT.insert('hot'))
print(newBT.insert('cold'))
