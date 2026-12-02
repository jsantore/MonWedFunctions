students= [{'Name': 'Theodore', 'GPA': 3.958140697686979, 'Credits': 66, 'Major': 'CYBF'},
           {'Name': 'Mateo', 'GPA': 2.611193820412885, 'Credits': 66, 'Major': 'MATH'},
           {'Name': 'Amelia', 'GPA': 2.013153807605521, 'Credits': 30, 'Major': 'CYBF'},
           {'Name': 'Sophia', 'GPA': 1.4466047026829498, 'Credits': 21, 'Major': 'CYBF'},
           {'Name': 'Olivia', 'GPA': 0.9697761595983714, 'Credits': 21, 'Major': 'CYBF'},
           {'Name': 'James', 'GPA': 1.3227334162850588, 'Credits': 31, 'Major': 'COMP'},
           {'Name': 'Isabella', 'GPA': 3.929695089750161, 'Credits': 19, 'Major': 'COMP'},
           {'Name': 'William', 'GPA': 2.398744093635759, 'Credits': 67, 'Major': 'CYBF'},
           {'Name': 'Liam', 'GPA': 0.4598431583067617, 'Credits': 18, 'Major': 'CYBF'},
           {'Name': 'Mia', 'GPA': 3.012648332018705, 'Credits': 100, 'Major': 'CYBF'},
           {'Name': 'Oliver', 'GPA': 1.2526979905842044, 'Credits': 112, 'Major': 'COMP'},
           {'Name': 'Elijah', 'GPA': 0.07917397184820274, 'Credits': 59, 'Major': 'COMP'},
           {'Name': 'Noah', 'GPA': 3.092726387006434, 'Credits': 113, 'Major': 'PHYS'},
           {'Name': 'Evelyn', 'GPA': 2.7485173384500765, 'Credits': 0, 'Major': 'COMP'},
           {'Name': 'Emma', 'GPA': 1.9727801262649876, 'Credits': 2, 'Major': 'MATH'},
           {'Name': 'Charlotte', 'GPA': 1.0564401803107923, 'Credits': 72, 'Major': 'MATH'},
           {'Name': 'Lucas', 'GPA': 0.2007982897434082, 'Credits': 34, 'Major': 'CYBF'},
           {'Name': 'Henry', 'GPA': 2.8662266258120246, 'Credits': 77, 'Major': 'MIS'},
           {'Name': 'Sofia', 'GPA': 2.1658142030549747, 'Credits': 15, 'Major': 'COMP'},
           {'Name': 'Eliana', 'GPA': 1.3536177475417968, 'Credits': 75, 'Major': 'CYBF'}]


def find_Students_on_probation(students, probation_func):
    for this_student in students:
        if probation_func(this_student):
            print(f"Student {this_student['Name'] }is on probation with a gpa of {this_student['GPA']}")

def grad_probation_check(student):
    if student['GPA'] < 3.0:
        return True
    else:
        return False

def undergrad_probation_check(student):
    return student['GPA'] < 2.0

def main():
    print("If these are grad student these students will be on probation")
    find_Students_on_probation(students, grad_probation_check)
    print()
    print("If these are undergrad student these will be on probation")
    find_Students_on_probation(students, undergrad_probation_check)

main()















