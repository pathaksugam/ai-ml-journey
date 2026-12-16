import matplotlib.pyplot as plt

study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 40, 50, 55, 65, 70, 80, 90]

plt.scatter(study_hours, marks, color = "green", s= 80, alpha=0.6)
plt.title("Studyhours vs marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid()
plt.show()

study_hours_1 = [8 ,7 ,6 ,5 ,4 ,3 ,2 ,1]
marks_1 = [35, 40, 50, 55, 65, 70, 80, 90]
plt.scatter(study_hours_1, marks_1, color = "red", s= 80, alpha=0.6)
plt.title("Studyhours vs marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid()
plt.show()


