def cart(arr):

    total = 0
    for i in range(len(arr)):
    #   name = arr[i][0]
    #   n = arr[i][2]
    #   qty = int(n)
      name = arr[i].split(" ")[0]
      x = arr[i].split(" ")[1]
      qty = int(x)
 

      if name == "M":
         total = total + qty * 500
      elif name == "J":
         total = total + qty * 3000
      elif name == "T":
         total = total + qty *  1500
      elif name == "P":
         total = total + qty * 10
    print("Total Price:",total)


cart(["M 3", "J 1", "T 2"])
cart(["M 1", "J 1", "T 1", "P 1"])
cart(["P 5", "M 2", "P 5"])
cart([])
cart(["J 0", "T 2"])
cart(["P 100", "J 10"])
         