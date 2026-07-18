for x in range(10):
    if x % 2 == 0:
        print("FLIPPER", x) 
    elif x % 5 == 0:
        print("SLIPPER", x)
    elif x % 3 == 0:
        pass
    elif x % 7 == 0:
        print("TIPPER", x)
    else:
        print(x)
