import Exercises as ex

if __name__ == "__main__":

    ex.qf(1, 2, 1)
    ex.qf(2, 3, 4)
    ex.qf(2, 3, 1)

    print(ex.recaman(9))
    print(ex.recaman(15))

    mylist = [1, -99, 89, 0, 234, 77, -748, 11]
    print(ex.sorting(mylist))

    l1 = ['a','b', 1, 2, 3, 5, 7, 11, 'hello']
    l2 = [2, 7, 11, 'hello', 'a']
    print(ex.intersection(l1,l2)) 
