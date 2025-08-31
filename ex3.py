#############################################################
# FILE : ex3.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION : number of functions helping us check various
# mathematical expressions
#############################################################

#1
# This function receives numbers from the user, adds them all up
# and then returns a list with their total sum
def input_list():
    string_to_user = [] #a list that will be filled with the numbers from the user
    total = 0 #counting from 0

    while True:
        user_input = input() #allowing the user to input the numbers
        if user_input == "": #so that when the user types this we know that the list is done
            break
        number = float(user_input)
        string_to_user.append(number) #so that the blank isn't part of the list
        total += number

    if len(string_to_user) == 0: #in the case that the user inputs a blank space in the beginning
        return [0]

    else:
        string_to_user.append(total)
        return string_to_user


#2
# This function helps us find the dot product of two vectors of the same size
def inner_product(vec_1, vec_2):
    if len(vec_1) != len(vec_2): #making sure that the lists are the same length
        return None

    if len(vec_1) == 0 or len(vec_2) == 0: #if the lists are empty
        return 0

    total = 0 #we will be using the total variable to keep track of the sum of the elements from the two lists
    for i in range(len(vec_1)): #because vec_1 is the same length as vec_2
        total += vec_1[i] * vec_2[i]

    return total


#3
# This function helps us understand whether a list of numbers is
# increasing or decreasing (strictly or not) with the help
# of the boolean expressions True and False
def sequence_monotonicity(sequence):
    if len(sequence) == 0 or len(sequence) == 1:
        return [True, True, True, True]

    is_non_strictly_increasing = True
    is_strictly_increasing = True
    is_non_strictly_decreasing = True
    is_strictly_decreasing = True

    for i in range(len(sequence) - 1):
        if sequence[i] > sequence[i + 1]: #non strictly increasing
            is_non_strictly_increasing = False

        if sequence[i]  >= sequence[i + 1]: #strictly increasing
            is_strictly_increasing = False

        if sequence[i] < sequence[i + 1]: #Non-strictly decreasing
            is_non_strictly_decreasing = False

        if sequence[i] <= sequence[i + 1]: #strictly decreasing
            is_strictly_decreasing = False

    return [is_non_strictly_increasing, is_strictly_increasing, is_non_strictly_decreasing, is_strictly_decreasing]



#4
# This function gives example sequences of certain monotonicity
# patterns or returns None if patterns are impossible
def monotonicity_inverse(def_bool):
    if def_bool[1] == True and def_bool[0] == False: #checking impossible combinations
        return None #because it would be illogical
    if def_bool[3] == True and def_bool[2] == False:
        return None

    #for example
    if def_bool == [True, True, False, False]:
        return [100,103,105,107]

    if def_bool == [True, False, False, False]:
        return [100,101,101,102]

    if def_bool == [False, False, True, True]:
        return [100,95,90,85]

    if def_bool == [False,  False, False, False]:
        return [100,99,100,100]

    if def_bool == [True, True, True, True]:
        return [0]

    if def_bool == [True, False, True, True]:
        return [100,100,99,98]

    if def_bool == [True, False, True, False]:
        return [100,100,100,99]

    if def_bool == [True, False, False, True]:
        return [100,101,101,100]

    if def_bool == [False, True, False, True]:
        return [100,101,100,99]


    return None


#5
#This function slides a 3x3 window over the matrix and sums up
#the elements inside that window at every position
# and at the end returns a new matrix of these sums
def convolve(mat):
    if len(mat) < 3 or len(mat[0]) < 3:
        return None

    result = []

    for i in range(len(mat) - 2): #len(mat) is at least 3
        row =[] # a new row for matrix

        for j in range(len(mat[0]) - 2):
            total = 0 #counting from 0
            for x in range(3): # because we have 3x3 window (rows)
                for y in range(3): ## because we have 3x3 window (columns)
                    total += mat[i + x][j + y]

            row.append(float(total)) # adding the sum to the row
        result.append(row) # adding the row to the result

    return result



 #6
 # This function adds up multiple vectors by adding their coordinate's
 # values across all vectors and returning a single summed vector
def sum_of_vectors(vec_lst):
    if len(vec_lst) == 0: # if we receive an empty list
        return None
    if vec_lst[0] == []: # if we receive an empty vector
        return []

    result = [0] * len(vec_lst[0]) #sum of all the vectors

    #going through each vector and each number in the vec_lst
    for vec in vec_lst:
        for i in range(len(vec)):
            result[i] = result[i] + vec[i]

    return result



#7
# This function helps find and count all pairs of vectors
# that are orthogonal to each other in the given list
def num_of_orthogonal(vectors):
    def calculating_dot(vec1, vec2): #a smaller function that helps us calculate the dot product of the vectors
        dot_product = 0
        for i in range(len(vec1)): #the lists have to be the same length
            dot_product += vec1[i] * vec2[i]
        return dot_product

    count = 0 # we will be counting the number of orthogonal pairs
    #the outer loop, the first vector
    for i in range(len(vectors)):
        #the inner loop, the second vector
        for j in range(i + 1, len(vectors)):
            dot_product = calculating_dot(vectors[i], vectors[j])
            if dot_product == 0:
                count += 1

    return count














