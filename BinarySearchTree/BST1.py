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
    preorder(rootNode.rightChild)

def inorder(rootNode):
    if not rootNode:
        return
    inorder(rootNode.leftChild)
    print(rootNode.data)
    inorder(rootNode.rightChild)

def postorder(rootNode):
    if not rootNode: 
        return
    postorder(rootNode.leftChild)
    postorder(rootNode.rightChild)
    print(rootNode.data)


from Queue import queue_dsa as queue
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
        print('root is found') 
    elif node<rootNode.data:
        if rootNode.leftChild.data == node:
            print('found')
        else:
            search(rootNode.leftChild,node)
    else:
        if rootNode.rightChild.data == node:

            print('found')
        else:
            search(rootNode.rightChild,node)      
    
def minimumValue(bstNode):
    curr = bstNode
    while curr.leftChild is not None:
        curr = curr.leftChild
    return curr

def deleteNode(rootNode,nodeValue):
    if rootNode is None:
        return rootNode
    if nodeValue<rootNode.data:
        rootNode.leftChild = deleteNode(rootNode.leftChild, nodeValue)
        
    elif nodeValue>rootNode.data:
        rootNode.rightChild = deleteNode(rootNode.rightChild, nodeValue)
    else: 
        if rootNode.leftChild is None:
            temp = rootNode.rightChild
            rootNode = None
            return temp
        
        if rootNode.rightChild is None:
            temp = rootNode.leftChild
            rootNode = None
            return temp
        
        temp = minimumValue(rootNode.rightChild)
        rootNode.data = temp.data
        rootNode.rightChild = deleteNode(rootNode.rightChild, temp.data)
    return rootNode

def deleteBST(rootNode): 
    rootNode.data = None
    rootNode.leftChild = None
    rootNode.rightChild = None
    return 'BST deleted'


newBST = BSTNode(None)
insert(newBST,70)
insert(newBST,60)
insert(newBST,50)
insert(newBST,30)
insert(newBST,10)
insert(newBST,5)
print(deleteBST(newBST))
levelorder(newBST)