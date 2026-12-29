def Electricity_bill(arr):
    total = 0
    for i in range(len(arr)):
        value = arr[i]
        
        if value <= 100 :
            total = total + value * 8
        elif value <=300 :
            total = total + (100 * 8) + (value - 100) * 12
        elif value > 300 :
            total = total + (100 * 8) + (200 * 12) + (value - 300) * 15
    print(total)
Electricity_bill([350,150,100])
Electricity_bill([100, 300, 301])
Electricity_bill([0, 100, 0])
Electricity_bill([])