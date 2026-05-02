## fibonacci sequence as a list
## using list function append
## fibonacci series can be formulated as F(n) = F (n-1) + F (n-2)
## fibonacci series starts from 0,1,1,2,3,5,8, and so on

F = [0,1]
for i in range (2,10):

        fib =  F[i-2] + F[i-1]
        F.append(fib)
        print(F)

'''
OUTPUT
[0, 1, 1]
[0, 1, 1, 2]
[0, 1, 1, 2, 3]
[0, 1, 1, 2, 3, 5]
[0, 1, 1, 2, 3, 5, 8]
[0, 1, 1, 2, 3, 5, 8, 13]
[0, 1, 1, 2, 3, 5, 8, 13, 21]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
'''



'''now let's draw this sequence using turtle graphics'''
import turtle as t
Import math as m

for i in range(len(F)):
    print(F[i])
    move = m.pi * F[i]
    move  = move / 90
    for angle in range(90):
        t.forward(move)
        t.left(1)


t.penup()
t.goto(0,0)
t.pendown()        
t.pencolor("blue")
for i in range(1,len(F)+1):
        
        t.backward(F[i])
        t.right(90)
        t.forward(F[i+1])
        t.left(90)
        t.forward(F[i+1])
        t.left(90)
        t.forward(F[i+1])


