# Arrays and Lists

Python does not have typical "array" types.  It uses most of the features of an array but has some additional features as well.  We will look at both arrays and lists


## Typical Array Characteristics

- The same data type
- Fixed length
- Add by index
- Looped through to can access to multiple items

The data structure that is commonly associated with an array in Python is called a list.  There are a few differences

## Typical List Characterstics Python
- Can be different data types (don't do this)
- Dynamic length (no fixed length..can be resized)
- Data is added to an array using functions/methods
- Can be looped through use typical structure or the cool for in loop
- Has some really cool features to make list/array functions easier to use

## Syntax to Work With Lists
To make a list in python we can do the following.  This is an empty list..WE DO NOT HAVE TO GIVE IT A SIZE

```python
my_list = []
```

If we want to initialize a list with data, we can do it in on step by adding the data inside the []

```python
my_list = ["Zach","Tim","Sam"]
```

We can still grab things from a list using an index.  Python's index starts at 0 instead of 1 (like most languages)

```python
print(my_list[0])  #this would print Zach
```
We can also modify list values using the index

```python
my_list[0] = "Sam" #this changes Zach to Sam
```

## Adding Data to a List
Adding data to a list is a bit different than using a typical array.  Since the list is dynamic in size, we can add data to it at anytime.  This is where cool Python functions/methods come in

To add things to a list we can use the .append() function to add items to a list.  The data we want to add to a list is in between the ()

```python
my_list.append("James")
```

## Looping Through a List
There are several methods to loop through a list.  When just grabbing data, the typical was is to use a for-in loop

The syntax looks like the following:

```python
for individual_item in list:
    print(individual_item)
```

The way a for in loop works, is that we give the loop variable a name that represents each individual item in the list, and use that variable to modify or show items in a list

This is an example of how this would work using my_list

```python
for name in my_list:
    print(name)
```