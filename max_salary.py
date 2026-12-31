def maxsalary(employees,salary):
    max_salary = salary[0]
    emp_index = 0
    for i in range(len(salary)):
        if max_salary < salary[i]:
            max_salary = salary[i]
            emp_index = i
    print(employees[emp_index])


emp_names = ["Kiran", "Meena", "John", "Divya", "Sam"]
salary = [60000, 85000, 75000, 90000, 50000]

maxsalary(emp_names,salary)