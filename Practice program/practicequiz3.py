'''to ask user to enter name of their
3 fav movies and store them in a list'''
movie = []
# mov1 = input("Enter 1st movie: ")
# mov2 = input("Enter 2nd movie: ")
# mov3 = input("Enter 3rd movie: ")
# movie.append(mov1)
# movie.append(mov2)
# movie.append(mov3)
# print(movie)
#or we can do the following
# movie.append(input("Enter 1st movie: "))
# movie.append(input("Enter 2nd movie: "))
# movie.append(input("Enter 3rd movie: "))
# print(movie)
'''to check if a list contains a palindrome of elemnts
(hint: use copy()method)'''
# lst = [1,2,3,2,1] #palindrome elements
# lst = [1,2,3,4,5] #not contain palindrome
# lst = ["a","b","b","a"]  #palindrome
# lst1 = lst.copy()
# lst.reverse()
# if(lst == lst1):print("it contains a palindrome of elements")
# else: 
#     print("not contain palindrome elements")

'''to count the number of students with A grade'''
# grade = ["C","D","A","A","B","B","A"]
# print(grade.count("A"))
'''store the above values in a list & sort
them from"A" to "D" '''
grade = ["C","D","A","A","B","B","A"]
grade.sort()
print(grade)