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

def inorder(rootNode):
    if not rootNode:
        return
    inorder(rootNode.leftChild)
    print(rootNode.data)
    inorder(rootNode.rightChild)

def postorder(rootNode):
    if not rootNode: 
        return
    preorder(rootNode.leftChild)
    preorder(rootNode.rightChild)
    print(rootNode.data)


import Queue.queue_dsa as queue
def levelorder(rootNode):
    if not rootNode:
        return
    else:
        customqueue = queue.Queue()
        customqueue.enqueue(rootNode)
        while not(customqueue.isEmpty()):
            root = customqueue.dequeue()
            print(root.value.data)
            if root.value.leftChild is not None:
                customqueue.enqueue(root.value.leftChild)
            if root.value.rightChild is not None:
                customqueue.enqueue(root.value.rightChild)

def search(rootNode,node):
    if rootNode.data == node:
        return 'root is found'
    elif node<rootNode.data:
        if rootNode.leftChild.data == node:
            return 'found'
        else:
            search(rootNode.leftChild,node)
    else:
        if rootNode.rightChild.data == node:
            return 'found'
        else:
            search(rootNode.rightChild,node)      
    return 'not found'
        


newBST = BSTNode(1)
insert(newBST,70)
insert(newBST,60)
insert(newBST,50)
insert(newBST,30)
insert(newBST,10)
insert(newBST,5)
levelorder(newBST)
print(search(newBST,30))