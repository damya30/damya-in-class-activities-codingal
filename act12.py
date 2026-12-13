empty_list = []
print()

numbers = [1, 2, 3, 4, 5]
print(numbers)

triples = [1, 2, 3] * 3
print(triples)

alist = [100, 200, 300, 400, 500]
alist = alist[::-1]
print(alist, "\n")

# function to check whether
# first and last character of words match
def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)

    print("List of words with first and last character same\n", lst)
    return ctr

count = match_words(['abc', 'cfc', 'xyz', 'aba', '1221'])
print("Number of words having first and last character same:", count)

L = [4, 5, 1, 2, 9, 7, 10, 8]
print("Original list :", L)

# Variable to store the sum of
# the list
count = 0

# Finding the sum
for i in L:
    count += i

# divide the total elements by
# number of elements
avg = count/len(L)

print("sum = ", count)
print("average = ", avg)

# Sorting the elements of the list
L.sort()

# printing the first element
print("Smallest element is:", L[0])

# printing the last element
print("Largest element is:", L[-1])