class BSTNode: 
    def __init__(self,data):
        self.data = data
        self.leftChild = None
        self.rightChild = None

def insert(rootNode,node):
    if rootNode.data is None:
        rootNode.data = node
    elif node<=rootNode.data:
        if rootNode.leftChild is None:
            rootNode.leftChild = BSTNode(node)
        else:
            insert(rootNode.leftChild, node)
    else:
        if rootNode.rightChild is None:
            rootNode.rightChild = BSTNode(node)
        else:
            insert(rootNode.rightChild, node)
    return 'node is inserted'

def preorder(rootNode):
    if not rootNode: 
        return
    print(rootNode.data)
    preorder(rootNode.leftChild)
    preorder(rootNode.rightchild)
        
newBST = BSTNode(1)
insert(newBST,70)
insert(newBST,60)
insert(newBST,50)
insert(newBST,30)
insert(newBST,10)
insert(newBST,5)
print(newBST.data)