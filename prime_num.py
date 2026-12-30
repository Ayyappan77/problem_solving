def prime_number(num):
    if num <= 1:
      print("Not a prime number")
    else:
        prime_num = True
        for i in range(2,num):
            if num % i == 0:
                prime_num = False
                break
        if prime_num:
            print("prime number")
        else:
            print("Not a prime number")

prime_number(7)
prime_number(2)
prime_number(12)
prime_number(17)
prime_number(15)
prime_number(1)
prime_number(0)
prime_number(-7)
    