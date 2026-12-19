def fun():
    x = 10
    print(x)

fun()
print(x)            #NameError: name 'x' is not defined
                    #x is the local variable defined in the fun() function.