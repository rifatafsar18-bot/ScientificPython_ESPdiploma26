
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
def sorting(mylist):
    mylist.sort()
    mylist.reverse()
    return mylist

     # Exercise 4: Intersection

def intersection(l1, l2):
  common = set(l1).intersection(set(l2))
  return common
