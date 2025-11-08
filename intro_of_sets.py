my_set = {1,2,3,4,5}
print(my_set)

#Mixed Data Types
my_set = {1.0, "Hi", (1,2,3,4)}
print(my_set)

my_set = set([1,2,3,4,5])
print(my_set)

my_set = {1,2,3,4,4,2,3,}
print(my_set,'\n')

#FIFO Model => First in, First out

print("The original set:")
my_set = {1,3,4,5,6,6}
print(my_set)
print("The first element is removed:")
print(my_set.pop())
print("After adding 7 to the set:")
my_set.add(7)
print(my_set,'\n')


#Intersection

set_1 = {1,2,3,4,5}
set_2 = {2,3,4,5,6}

print("Original:")
print(set_1)
print(set_2)

print("Intersected:")
setz = set_1.intersection(set_2)
print(setz)