class MultiStack:
    def __init__(self,stackSize):
        self.numberstacks = 3
        self.custList = [0] * [stackSize*self.numberstacks]
        self.sizes = [0] * self.numberstacks
        self.stacksize = stackSize

    def isFull(self,stacknum):
        if self.sizes[stacknum] == self.stacksize:
            return True
        else:
            return False
        
    def isEmpty(self,stacknum):
        if self.sizes[stacknum] == 0:
            return True
        else:
            return False

    def indexOftop(self,stacknum):
        if self.isEmpty():
            return 'nothing to return'
        else:
            return self.