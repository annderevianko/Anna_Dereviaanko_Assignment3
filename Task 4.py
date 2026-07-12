employees = [
    {"name": "Олена", "department": "Marketing", "salary": 25000},
    {"name": "Ігор", "department": "IT", "salary": 55000},
    {"name": "Наталія", "department": "Marketing", "salary": 28000},
    {"name": "Олег", "department": "HR", "salary": 22000},
    {"name": "Андрій", "department": "IT", "salary": 48000},
    {"name": "Марія", "department": "IT", "salary": 52000}
]

def get_department_stats(employee_list, target_dept):
    count = 0
    summ_salary = 0
    avg_salary = 0
    maxx_salary = 0
    top_earner = ""

    for dep in employee_list:
        if dep["department"] == target_dept:
            count += 1
            summ_salary += dep["salary"]
            avg_salary = round(summ_salary / count, 2)
            if dep['salary'] > maxx_salary:
                maxx_salary = dep['salary']
                top_earner = dep['name']
    return {
        'department': target_dept,
        'max_salary': maxx_salary,
        'average_salary': avg_salary,
        'top_earner': top_earner,
        'count': count
    }


print(get_department_stats(employees, 'IT'))
print(get_department_stats(employees, 'Marketing'))
print(get_department_stats(employees, 'HR'))
