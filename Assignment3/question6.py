#6.Write a Program to display 
#1. Datatype
#2.Memory address
#3.Size in bytes 
# of a variable entered by user
from sys import getsizeof

var = input("Enter a string variable: ")
print("Datatype of variable is: ",type(var))
print("Memory address of variable is: ",id(var))
print("Size of variable in bytes: ",getsizeof(var))


var = int(input("Enter a integer variable: "))
print("Datatype of variable is: ",type(var))
print("Memory address of variable is: ",id(var))
print("Size of variable in bytes: ",getsizeof(var))

var = float(input("Enter a float variable: "))
print("Datatype of variable is: ",type(var))
print("Memory address of variable is: ",id(var))
print("Size of variable in bytes: ",getsizeof(var))