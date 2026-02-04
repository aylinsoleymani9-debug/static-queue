class Queue:
    def __init__(self, max):
        self.max = max
        self.list = [None] * max
        self.front = -1
        self.rear = -1

    def insert(self, x):
        if self.rear >= self.max - 1:
            print("Queue is full")
            return
        if self.front == -1:
            self.front = 0
            self.rear = 0
            self.list[self.rear] = x
            return
        self.rear += 1
        self.list[self.rear] = x

    def delete(self):
        if self.front == -1:
            print("Queue is empty")
            return
        k = self.list[self.front]
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front += 1
        return k

    def show_valid(self):
        if self.front == -1:
            print("Queue is empty")
            return
        for i in range(self.front, self.rear + 1):
            print(self.list[i])

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return self.rear >= self.max - 1
