grades={
    "Dheepesh":92,
    "Tanish":78,
    "Bathri":85,
    "Eshwaran":90,
    "Sadhana":64,
}
total=0
for score in grades.values():
    total+=score
average=total/len(grades)
print("Class average is :",average)
top=max(grades,key=grades.get)
bottom=min(grades,key=grades.get)
print("Top scorer :",top,"scored",grades[top])
print("Bottom scorer :",bottom,"scored",grades[bottom])
name=input("Enter a student name :")
print(name,"scored:",grades.get(name,"Student not found"))