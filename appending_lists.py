#create a list with values..this is how to do so
list_of_names = ["Zach","Tim", "James"]

#in python, becauses lists are dynamic we cannot just declare an index value to ADD data to a list (like in this case list_of_names[3] = "Johnny")

#if we want to add data to a list, instead we have to use the built-in .append() method/function/feature
list_of_names.append("Johnny")

#we can use a debugging feature in python to print out a list..this is just for view purposes and should not be done as data read to the user
print(list_of_names)