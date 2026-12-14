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
        offset = stacknum * self.stacksize
        return offset + self.sizes[stacknum]-1

    def push(self,value,stacknum):
        if self.isFull(stacknum):
            return 'stack is full'
        else:
            self.sizes[stacknum] +=1
            self.custList[self.indexOftop(stacknum)] = value
    def pop(self,stacknum):
        if self.isEmpty(stacknum):
            return 'stack is empty'
        else:
            value = self.custList(self.indexOftop(stacknum))
            self.custList(self.indexOftop(stacknum)) == 0
            self.sizes[stacknum]-=1
            return value
    def peek(self,stacknum):
        if self.isEmpty(stacknum):
            return 'stack is empty'
        else:
            value = self.custList[self.indexOftop(stacknum)]
            return value

customStack = MultiStack()
print(customStack.isFull(0))
