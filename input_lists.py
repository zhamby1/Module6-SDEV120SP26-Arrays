#the cool thing about lists, is since they are not fixed, we dont ask the user how many items they wish to enter.
#instead we can use a while loop to keep going until they are finished enter data

#lets have the user keep enter test scores...when they enter a -1 for a test score, we will exit the loop.  Because -1 is impossible for a test-score, it will be our flag

#we will then average the test scores for the class

average = 0
sum = 0
test_scores = []
#priming input
tscore_input = float(input("Please enter a value for test scores. When done press -1 and enter to exit "))

while tscore_input != -1:
    test_scores.append(tscore_input)
    tscore_input = float(input("please enter another number or -1 to exit "))

#we can use a for loop on the test_scores list to create a sum
for score in test_scores:
    sum = sum + score

#we need to get our average..we, however do not know how long the list is because we didnt set a size
#that is OK! python has the len() function to see how many items are in a list
average = sum / len(test_scores)
print("Your average is", average)