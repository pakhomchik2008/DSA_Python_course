class Queue:
    def __init__(self):
        self.items = []

    def __str__(self):
        values = ''
        for item in self.items:
            values += str(item)
        return ''.join(values)

    def isEmpty(self):
        if len(self.items) == 0:
            return True
        else:
            return False
    def enqueue(self,value): #insert at the end of the list
        self.items.append(value)
        return 'element is inserted at the end of the queue'
    

queue = Queue()
print(queue.isEmpty())