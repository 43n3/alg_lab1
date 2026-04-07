#Реализация очереди с использованием двух стеков.

stack1 = []
stack2 = []
def enqueue(x):
    stack1.append(x)
def dequeue():
    if not stack2:
        while stack1:
            stack2.append(stack1.pop())
    return stack2.pop()
n = int(input())
for _ in range(n):
    s = input().split()

    if s[0] == "enqueue":
        enqueue(int(s[1]))
    elif s[0] == "dequeue":
        print(dequeue())