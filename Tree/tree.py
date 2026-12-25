# class TreeNode:
#     def __init__(self,data,children = []):
#         self.data = data
#         self.children = children

#     def __str__(self,level=0):
#         ret = ' ' * level + str(self.data) + '\n'
#         for child in self.children:
#             ret+= child.__str__(level+1)
#         return ret
#     def add_child(self,TreeNode):
#         self.children.append(TreeNode)

# tree = TreeNode('Drinks', [])
# cold = TreeNode('Cold', [])
# hot = TreeNode('Hot', [])
# tree.add_child(cold)
# tree.add_child(hot)

# tea = TreeNode('tea',[])
# cola = TreeNode('cola',[])
# fanta = TreeNode('cola',[])
# cold.add_child(cola)
# cold.add_child(fanta)
# hot.add_child(tea)
# print(tree)


# class TreeNode:
#     def __init__(self,data):
#         self.data = data
#         self.leftchild = None
#         self.rightChild = None
#     def preorder(self):
        

# newBT = TreeNode("Drinks")
# leftChild = TreeNode("Hot")
# tea = TreeNode("Tea")
# coffee = TreeNode("Coffee")
# leftChild.leftChild = tea
# leftChild.rightChild = coffee
# rightChild = TreeNode("Cold")
# newBT.leftChild = leftChild
# newBT.rightChild = rightChild

# def preorder(rootNode):
#     if not rootNode:
#         return
#     print(rootNode.data)
#     preorder(rootNode.leftChild)
#     preorder(rootNode.rightChild)

# preorder(newBT)



import Queue.queue_dsa as queue
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None

newBT = TreeNode("Drinks")
leftChild = TreeNode("Hot")
tea = TreeNode("Tea")
coffee = TreeNode("Coffee")
leftChild.leftChild = tea
leftChild.rightChild = coffee
rightChild = TreeNode("Cold")
newBT.leftChild = leftChild
newBT.rightChild = rightChild

def preOrderTraversal(rootNode):
    if not rootNode:
        return
    print(rootNode.data)
    preOrderTraversal(rootNode.leftChild)
    preOrderTraversal(rootNode.rightChild)

def inorder(rootNode):
    if not rootNode:
        return
    inorder(rootNode.leftChild)
    print(rootNode.data)
    inorder(rootNode.rightChild)

def postOrder(rootNode):
    if not rootNode:
        return
    postOrder(rootNode.leftChild)
    postOrder(rootNode.rightChild)
    print(rootNode.data)

def gleborder(rootNode):
    if not rootNode:
        return
    gleborder(rootNode.rightChild) # -----> O(n/2) --> total time complexity: O(n)
    gleborder(rootNode.leftChild)    # ---> Space complexity: O(n)
    print(rootNode.data)

def LevelOrder(rootNode):
    if not rootNode:
        return
    else:
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)   # -----> O(1)
        while not(customQueue.isEmpty()):   # -----> O(n)
            root = customQueue.dequeue()
            print(root.value.data)
            if root.value.leftChild is not None:
                customQueue.enqueue(root.value.leftChild)
            if root.value.rightChild is not None:
                customQueue.enqueue(root.value.rightChild)


def searchBT(rootNode, nodeValue):
    if not rootNode:
        return
    else:
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty():
            root = customQueue.dequeue()
            if nodeValue == root.value.data:
                return f'{root.value.data} is found'
            if root.value.leftChild is not None:
                customQueue.enqueue(root.value.leftChild)
            if root.value.rightChild is not None:
                customQueue.enqueue(root.value.rightChild)
        return 'not found'

def insertNodeBT(rootNode, newNode):
    if not rootNode:
        rootNode = newBT
    else:
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty():
            root = customQueue.dequeue()
            if root.value.leftChild is not None:
                customQueue.enqueue(root.value.leftChild)
            else:
                root.value.leftChild = newNode
                return 'Success'
            if root.value.rightChild is not None:
                customQueue.enqueue(root.value.rightChild)
            else:
                root.value.rightChild = newNode
                return 'Success'

def getDeepest(rootNode):
    if not rootNode:
        return
    else:
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty():
            root = customQueue.dequeue()
            if root.value.leftChild is not None:
                customQueue.enqueue(root.value.leftChild)
            if root.value.rightChild is not None:
                customQueue.enqueue(root.value.rightChild)
        deepestNode = root.value
        return deepestNode

def deleteDeepest(rootNode, dNode):
    if not rootNode:
        return
    else:
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty():
            root = customQueue.dequeue()
            if root.value is dNode:
                root.value = None
                return 'success'
            if root.value.rightChild:
                if root.value.rightChild is dNode:
                    root.value.rightChild = None
                    return
                else:
                    customQueue.enqueue(root.value.rightChild)
            if root.value.leftChild:
                if root.value.leftChild is dNode:
                    root.value.leftChild = None
                    return
                else:
                    customQueue.enqueue(root.value.leftChild)


def deleteNodeBT(rootNode, node):
    if not rootNode:
        return 'Bt doesnt exist'
    else:
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not(customQueue.isEmpty()):
            root = customQueue.dequeue()
            if root.value.data == node:
                dNode = getDeepest(rootNode)
                root.value.data = dNode.data
                deleteDeepest(rootNode,dNode)
                return 'success'
            if root.value.leftChild is not None:
                customQueue.enqueue(root.value.leftChild)
            if root.value.rightChild is not None:
                customQueue.enqueue(root.value.rightChild) 
        return 'failed'



def deleteBT(rootNode):
    rootNode.data = None
    rootNode.leftChild = None
    rootNode.rightChild = None
deleteNodeBT(newBT,'Coffee')
LevelOrder(newBT)