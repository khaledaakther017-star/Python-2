# Initialize dictionary
test_dict = {'Codingal' : 2, 'is' : 2, 'for' : 2, 'Coding' : 2}

#printing original dictionary
print("The original dicitonary : " + str(test_dict))

#Initialise value
K = 2

# Using loop
# Selective key value in dictionary
res = 0
for key in test_dict:
    if test_dict[key] == K:
        res = res + 1

#print result
print("Frequency of K is : " + str(res))