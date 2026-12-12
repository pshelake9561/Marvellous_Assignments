# What is difference between
# a = 10
# b = 10    and
# a = [10]
# b = [10]
# Explain using id() functoin


a = 10
b = 10
print(id(a))        #140705625843248
print(id(b))        #140705625843248

# Python reuses immutable objects, both variables point to the same object in memory.

a = [10]
b = [10]
print(id(a))        #2019190307968
print(id(b))        #2019191850240

# Above both variables are type of list. List is mutable so, both variables point to different address in memory.
