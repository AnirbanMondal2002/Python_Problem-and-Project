#Highest Number using for loop
Student_Score = [180,124,165,173,189,169,146]

#using max() function
Max = max(Student_Score)
print(Max)

# Using for loop
maxscore = 0

for score in Student_Score:
    if score>maxscore:
        maxscore = score
print(maxscore)
