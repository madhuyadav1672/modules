def calculate_net_salary(basic_salary,tax_percentage):
    tax_amount = basic_salary * (tax_percentage /100)
    net_salary = basic_salary - tax_amount
    return net_salary
print("salary calculation")
net_salary = calculate_net_salary(50000,10)
print("net salary:",net_salary,"\n")