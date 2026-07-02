#1.Write a program to store seven fruits in a list entread by the user.
fruits = []

f1 = input("Enter fruit name: ")
f2 = input("Enter fruit name: ")
f3 = input("Enter fruit name: ")
f4 = input("Enter fruit name: ")
f5 = input("Enter fruit name: ")
f6 = input("Enter fruit name: ")
f7 = input("Enter fruit name: ")

fruits.append(f1)
fruits.append(f2)
fruits.append(f3)
fruits.append(f4)
fruits.append(f5)
fruits.append(f6)
fruits.append(f7)

print(fruits)

#2.Write a program to accept marks of 6 students and display them in a sorted manner.
marks = []

f1 = int(input("Enter marks here: "))
f2 = int(input("Enter marks here: "))
f3 = int(input("Enter marks here: "))
f4 = int(input("Enter marks here: "))
f5 = int(input("Enter marks here: "))
f6 = int(input("Enter marks here: "))

marks.append(f1)
marks.append(f2)
marks.append(f3)
marks.append(f4)
marks.append(f5)
marks.append(f6)

marks.sort()
print(marks)

#3.Check that a type cannot be change in python.
a = (12,23,"Crime",7.7)
a["7.7"] = 7  ## tuple immutable data type in python 

#4.Write a program to sum a list with 4 numbers.
num = (1,2,3,7)
print(sum(num))

#5.Write a program to count the number of zeros in the following tuple.
# a = (7,0,8,0,0,9)
a = (7,0,8,0,0,9)
count_zero = a.count(0)
print(count_zero)

#6.Create a list of 5 numbers and print the first element.
num = [12,23,34,45,56]
n = num[0]
print(n)

#7.Create a list and print the last element.
last_element = [12,"Crime",7.77,False,"I an Mahan"]
n = last_element[-1]
print(n)

#8.Find the length of a list.
length = [13,7.77,45.0,"Crime","Group",4565,"mm"]
print(len(length))

#9.Change the second element of a list.
change_element = [13,7.77,45.0,"Crime","Group",4565,"mm"]
change_element[1] = "MANSIM"  ## use index 1 
print(change_element)

#10.Add a new item using append().
add_new = [13,7.77,"Crime","Group",4565]
add_new.append("MAURYA")
print(add_new)

#11.Insert an item at index 2 using insert().
item = [13,7.77,"Crime","Group",4565]
item.insert(2,"MM")
print(item)

#12.Remove an item using remove().
item = [13,7.77,"Crime","Group",4565]
item.remove(7.77)
print(item)

#13.Remove the last item using pop().
item = [13,7.77,"Crime","Group",4565]
item.pop(-1)
print(item)

#14.Print all elements using a for loop.
item = [13,7.77,"Crime","Group",4565]
for i in item:
    print(i)

#15.Take 5 numbers from the user and store them in a list.
five = []

f1 = input("Enter number: ")
f2 = input("Enter number: ")
f3 = input("Enter number: ")
f4 = input("Enter number: ")
f5 = input("Enter number: ")

five.append(f1)
five.append(f2)
five.append(f3)
five.append(f4)
five.append(f5)

print(five)

#16.Find the largest number in a list.
item = [13,45,65,77]
mm = max(item)
print(mm)

#17.Find the smallest number in a list.
item = [13,45,65,77]
mm = min(item)
print(mm)

#18.Find the sum of all numbers in a list.
item = [1,5,5,7]
print(sum(item))

#19.Find the average of the numbers. ## Formula: sum(list) / len(list)
item = [1,5,5,7]
average = sum(item) / len(item)
print(average)

#20.Count how many times a number appears in a list.
item = [1,5,5,7,1,7,7]
c = item.count(1)
print(c)

#21.Check whether a number exists in a list.
item = [13,45,65,77]

result = 77 in item  ### METHOD FIRST 
print(result) 

print(77 in item)  ### METHOD SECOND

#22.Reverse a list.
item = [13,45,65,77]
item.reverse()
print(item)

#23.Sort a list in ascending order.
listed = [13,5,0,7,10,2,77]
listed.sort()
print(listed)

#24.Sort a list in descending order.
listed = [13,5,0,7,10,2,77]
listed.sort(reverse=True)
print(listed)

#######***  Tuple Questions ***#######
#25.Create a tuple of 5 colors.
color = ("gray","yello","orange","blue","black")
print(color)

#26.Print the first element of a tuple.
element = ("gray","yello","orange","blue","black")
first = element[0]
print(first)

#27.Print the last element of a tuple.
element = ("gray","yello","orange","blue","black")
last = element[-1]
print(last)

#28.Find the length of a tuple.
element = ("gray","yello","orange","blue","black")
print(len(element))

#29.Count how many times a value appears in a tuple.
element = ("gray","yello","orange","blue","black","black")
count = element.count("black")
print(count)

#30.Find the index of an element in a tuple.
element = ("gray","yello","orange","blue","black")
m = element.index("black")
print(m)

#31.Check whether an element exists in a tuple.
element = ("gray",7,"orange","blue",5.2)
print(7 in element)

#32.Convert a tuple into a list.
my_tuplee = ("gray",7,"orange","blue",5.2)
my_list = list(my_tuplee)
print(my_list)

#33.Convert a list into a tuple.
my_list = [12,23,3,45,"Crime",45.4]
new_tuple = tuple(my_list)
print(new_tuple)

#34.Print all tuple elements using a for loop.
tuplee = ("gray",7,"orange","blue",5.2)
for i in tuplee:
    print(i)

#35.Sum of the tuple.
item = (1,2,3,4,5)
print(sum(item))

