t = (1,2,3,4)
s_input = int(input("Enter a value to find index"))
if s_input in list(t):
    for x in t:
        if  x == s_input:
            print(x.index())
else:
    print("Input number doesn't exists")