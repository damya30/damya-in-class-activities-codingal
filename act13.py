tuplex = ("tuple", False, 3.2, 1)
print(tuplex)

tuplex = (1, 0, 2, 8, 3, 1)
print(tuplex)

tuplex = tuplex + (9, )
print(tuplex)

tuplex = (50, 10, 60, 70, 50)
print(tuplex.count(50))

tuplex = (2, 4, 3, 5, 4, 6, 7, 8, 1)
_slice = tuplex[3:5]
print(_slice)

_slice = tuplex[::6]
print(_slice)

def palin(r):
    e = len(r) -1
    s = 0
    while(s<e):
        if r[s] != r[e]:
            return False
        s += 1
        e -= 1
    return True

r = (1, 2, 3, 3, 2, 1)
if(palin(r)):
    print("The tuple is a flip flop")

else: 
    print("The tuple is not a flip flop")
