a = int(input())
b = int(input())
d = int(input())




def gcd3num(a,b,d):
    while b > 0:
        temp = b 
        b = a % b
        a = temp 
    c = a
    while d > 0:
        temp = d 
        d = c % d
        c = temp
    print("Gcd:",c)


gcd3num(a,b,d)