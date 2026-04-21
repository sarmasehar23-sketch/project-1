import pandas as pd
class Student:
    def __init__(self, name, math_score, science_score):
        self.name = name
        self.math_score = math_score
        self.science_score = science_score
        self.status = ""
    def check_status(self):
        avg = (self.math_score + self.science_score) / 2
        if avg >= 50:
            self.status = "Pass"
        else:
            self.status = "Fail"
df = pd.read_csv("raw_grades.csv")
df.fillna(0, inplace=True)
students_list = []
for index, row in df.iterrows():
    s = Student(row["Student_name"], row["Math_score"], row["Science_score"])
    s.check_status()
    students_list.append({
        "Student_Name": s.name,
        "Math_score": s.math_score,
        "Science_score": s.science_score,
        "Status": s.status,
        "School_Year" : "2023-2024"
    })
final_df = pd.DataFrame(students_list)
final_df.to_csv("final_grades.csv", index=False)
print(final_df)
