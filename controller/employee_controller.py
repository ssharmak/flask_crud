from flask import Blueprint, request, jsonify
from service.employee_service import (
    add_employee, get_all_employees, get_employee_by_id,
    update_employee, delete_employee, get_employees_with_min_salary
)

employee_bp = Blueprint("employee", __name__)

# Create Employee
@employee_bp.route("", methods=["POST"])
def create_employee():
    data = request.get_json()
    emp = add_employee(data)
    return jsonify(emp.to_dict()), 201

# Get All Employees
@employee_bp.route("", methods=["GET"])
def fetch_employees():
    employees = get_all_employees()
    return jsonify([emp.to_dict() for emp in employees]), 200

# Get Employee by ID
@employee_bp.route("/<int:emp_id>", methods=["GET"])
def fetch_employee(emp_id):
    emp = get_employee_by_id(emp_id)
    if emp:
        return jsonify(emp.to_dict()), 200
    return jsonify({"error": "Employee not found"}), 404

# Update Employee
@employee_bp.route("/<int:emp_id>", methods=["PUT"])
def modify_employee(emp_id):
    data = request.get_json()
    emp = update_employee(emp_id, data)
    if emp:
        return jsonify(emp.to_dict()), 200
    return jsonify({"error": "Employee not found"}), 404

# Delete Employee
@employee_bp.route("/<int:emp_id>", methods=["DELETE"])
def remove_employee(emp_id):
    emp = delete_employee(emp_id)
    if emp:
        return jsonify({"message": "Employee deleted"}), 200
    return jsonify({"error": "Employee not found"}), 404

# Query by Salary
@employee_bp.route("/salary/<int:min_salary>", methods=["GET"])
def employees_min_salary(min_salary):
    employees = get_employees_with_min_salary(min_salary)
    return jsonify([emp.to_dict() for emp in employees]), 200
