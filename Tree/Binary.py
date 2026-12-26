class BinaryTree:
    def __init__(self,size):
        self.customList = size*[None]
        self.lastUsedIndex = 0
        self.maxSize = size

    def insert(self, value):
        if len(self.customList)+1 == self.maxSize: 
            return 'finary tree is full'
        self.customList[self.lastUsedIndex+1] = value
        self.lastUsedIndex+=1
        return 'value inserted'

    def search(self,nodeValue):
        for i in range(len(self.customList)):
            if self.customList[i+1]== nodeValue:
                return 'Found'
        return 'not found'

    def preorder(self,index): 
        if index>self.lastUsedIndex:
            return 
        print(self.customList[index])
        self.preorder(index*2)
        self.preorder(index*2 +1 )

    def inorder(self,index):
        if index>self.lastUsedIndex:
            return
        self.inorder(index*2)
        print(self.customList[index])   # time complexity ----> O(n)
        self.inorder(index*2+1)  
        
    def postorder(self,index):
        if index>self.lastUsedIndex:
            return
        self.postorder(index*2)
        self.postorder(index*2+1)
        print(self.customList[index])

    def levelOrder(self,index):
        for i in range(index,self.lastUsedIndex+1):
            print(self.customList[i])   #Time,Space complexity O(n)


    def deleteNode(self,node):
        for i in range(1,self.lastUsedIndex+1):
            if self.customList[i] == node:
                self.customList[i] == self.customList[self.lastUsedIndex]
                self.customList[i] = None
                self.lastUsedIndex-=1
                return 'node has been successfully deleted'


    def deleteBT(self):
        self.customList = None
        return ' BT has been successfully deleted'

newBT = BinaryTree(8)
newBT.insert('drinks')
newBT.insert('hot')
newBT.insert('cold')
newBT.insert('tea')
newBT.insert('coffee')

newBT.deleteNode('tea')


newBT.preorder(1)