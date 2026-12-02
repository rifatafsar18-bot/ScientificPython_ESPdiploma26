
     # Exercise 1: Quadratic eduation

def qf(a, b, c):
     d = b**2 - 4*a*c

     if d > 0:
       x = [(-b + d**0.5)/(2*a), (-b - d**0.5)/(2*a)]
       print(x)

     elif d == 0:
       x = -b/(2*a)
       print(x)

     else:
       print("roots are not real")  

   # Exercise 2: Recaman Series         

def recaman(N):
    a = [0]

    for n in range(1, N):
        if a[n-1] - n > 0 and a[n-1] - n not in a:
            a.append(a[n-1] - n)
        else:
            a.append(a[n-1] + n)

    return a

    # Exercise 3: list sorting

mylist=[1,-99,89,0,234,77,-748,11]
mylist.sort()
mylist.reverse()
print(mylist)

     # Exercise 4: Intersection

l1 = ['a','b',1, 2, 5, 7, 11, 'hello']
l2 = [2, 7, 13, 'hello']
common = set(l1).intersection(set(l2))
print(common)
