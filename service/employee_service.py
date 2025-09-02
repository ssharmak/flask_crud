from model.employee_model import Employee, db

def add_employee(data):
    new_emp = Employee(
        name=data['name'],
        email=data['email'],
        designation=data['designation'],
        salary=data['salary']
    )
    db.session.add(new_emp)
    db.session.commit()
    return new_emp

def get_all_employees():
    return Employee.query.all()

def get_employee_by_id(emp_id):
    return Employee.query.get(emp_id)

def update_employee(emp_id, data):
    emp = Employee.query.get(emp_id)
    if emp:
        emp.name = data.get('name', emp.name)
        emp.email = data.get('email', emp.email)
        emp.designation = data.get('designation', emp.designation)
        emp.salary = data.get('salary', emp.salary)
        db.session.commit()
    return emp

def delete_employee(emp_id):
    emp = Employee.query.get(emp_id)
    if emp:
        db.session.delete(emp)
        db.session.commit()
    return emp

def get_employees_with_min_salary(min_salary):
    return Employee.query.filter(Employee.salary > min_salary).all()
