import numpy as np

marks = np.array([
    [75, 80, 85],
    [60, 70, 65],
    [90, 95, 92],
    [55, 60, 58],
    [85, 88, 90]
])


#Exercise 1
#display complete array
print(marks)

#display average of all marks
print(marks.mean(axis = 0))

#find maximum and minimum marks
print(marks.max(axis = 0))
print(marks.min(axis = 0))

#Calculate avg marks in each subjects
print(np.mean(marks[:,0]))
print(np.mean(marks[:,1]))
print(np.mean(marks[:,2]))

#calculate avg marks of each students
print(np.mean(marks[0,:]))
print(np.mean(marks[1,:]))
print(np.mean(marks[2,:]))
print(np.mean(marks[3,:]))
print(np.mean(marks[4,:]))

#Exercise 2
#Add 5 marks to every element
print(marks+5)
#Convert into percentage
print(marks)
#Transpose the array
print(marks.T)
#Reshape the array into 3 rows and 5 columns
print(marks.reshape(3,5))
#Find the student index with the highest average marks.
avg = marks.mean(axis = 1)
highavg = np.max(avg)
print(highavg)


