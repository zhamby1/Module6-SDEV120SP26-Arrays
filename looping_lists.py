#create a list with values..this is how to do so
list_of_names = ["Zach","Tim", "James"]

#in python, becauses lists are dynamic we cannot just declare an index value to ADD data to a list (like in this case list_of_names[3] = "Johnny")

#if we want to add data to a list, instead we have to use the built-in .append() method/function/feature
list_of_names.append("Johnny")

#if we want to then grab all the items in our list to display it to a user we can use the for-in loop
#for variable_for_ind_item_name in list:
for name in list_of_names:
    #anytime we want to see an individual thing in the list we use the word name to represent each individual item in this list to be showed or modified
    print(name)