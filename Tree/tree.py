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
    gleborder(rootNode.rightChild)
    gleborder(rootNode.leftChild)
    print(rootNode.data)
    
# preOrderTraversal(newBT)
# inorder(newBT)
# postOrder(newBT)
gleborder(newBT)