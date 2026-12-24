def leap_year(years):
    if years is None or len(years)==0:
        print("Invalid")
    else:
        for i in range(len(years)):
            if years[i] % 400 == 0 or years[i]%100!=0 and years[i]%4==0:
                print(years[i])

leap_year([2000,2004,1900,2023])
leap_year([2001,1999,2011,2024])
leap_year([])
leap_year(None)
