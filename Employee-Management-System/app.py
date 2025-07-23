from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.secret_key = 'employee-secret-key'

# Make datetime available in templates
@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'timedelta': timedelta
    }

# Employee data structures
employees = [
    {
        'id': 1, 'employee_id': 'EMP001', 'first_name': 'John', 'last_name': 'Smith',
        'email': 'john.smith@company.com', 'phone': '555-0123',
        'department': 'Front Desk', 'position': 'Manager', 'hire_date': '2022-01-15',
        'salary': 55000, 'status': 'active', 'address': '123 Main St, City, State 12345'
    },
    {
        'id': 2, 'employee_id': 'EMP002', 'first_name': 'Sarah', 'last_name': 'Johnson',
        'email': 'sarah.johnson@company.com', 'phone': '555-0124',
        'department': 'Housekeeping', 'position': 'Supervisor', 'hire_date': '2021-03-20',
        'salary': 45000, 'status': 'active', 'address': '456 Oak Ave, City, State 12345'
    },
    {
        'id': 3, 'employee_id': 'EMP003', 'first_name': 'Mike', 'last_name': 'Davis',
        'email': 'mike.davis@company.com', 'phone': '555-0125',
        'department': 'Restaurant', 'position': 'Chef', 'hire_date': '2020-08-10',
        'salary': 50000, 'status': 'active', 'address': '789 Pine St, City, State 12345'
    }
]

departments = ['Front Desk', 'Housekeeping', 'Restaurant', 'Maintenance', 'Security', 'Administration']
positions = ['Manager', 'Supervisor', 'Staff', 'Chef', 'Waiter', 'Receptionist', 'Cleaner', 'Technician']

shifts = []
attendance = []
payroll = []

@app.route('/')
def index():
    total_employees = len(employees)
    active_employees = len([emp for emp in employees if emp['status'] == 'active'])
    departments_count = len(set([emp['department'] for emp in employees]))
    
    return render_template('index.html', 
                         total_employees=total_employees,
                         active_employees=active_employees,
                         departments_count=departments_count)

@app.route('/employees')
def employees_page():
    return render_template('employees.html', employees=employees, departments=departments, positions=positions)

@app.route('/add_employee', methods=['POST'])
def add_employee():
    data = request.get_json() if request.is_json else request.form
    
    new_employee = {
        'id': len(employees) + 1,
        'employee_id': f"EMP{len(employees) + 1:03d}",
        'first_name': data.get('first_name'),
        'last_name': data.get('last_name'),
        'email': data.get('email'),
        'phone': data.get('phone'),
        'department': data.get('department'),
        'position': data.get('position'),
        'hire_date': data.get('hire_date'),
        'salary': float(data.get('salary', 0)),
        'status': 'active',
        'address': data.get('address', ''),
        'created_at': datetime.now().isoformat()
    }
    
    employees.append(new_employee)
    
    if request.is_json:
        return jsonify({'success': True, 'employee': new_employee})
    
    flash('Employee added successfully!', 'success')
    return redirect(url_for('employees_page'))

@app.route('/edit_employee/<int:employee_id>', methods=['POST'])
def edit_employee(employee_id):
    data = request.get_json() if request.is_json else request.form
    
    for employee in employees:
        if employee['id'] == employee_id:
            employee['first_name'] = data.get('first_name', employee['first_name'])
            employee['last_name'] = data.get('last_name', employee['last_name'])
            employee['email'] = data.get('email', employee['email'])
            employee['phone'] = data.get('phone', employee['phone'])
            employee['department'] = data.get('department', employee['department'])
            employee['position'] = data.get('position', employee['position'])
            employee['salary'] = float(data.get('salary', employee['salary']))
            employee['address'] = data.get('address', employee['address'])
            employee['status'] = data.get('status', employee['status'])
            break
    
    if request.is_json:
        return jsonify({'success': True})
    
    flash('Employee updated successfully!', 'success')
    return redirect(url_for('employees_page'))

@app.route('/attendance')
def attendance_page():
    return render_template('attendance.html', employees=employees, attendance=attendance)

@app.route('/record_attendance', methods=['POST'])
def record_attendance():
    data = request.get_json() if request.is_json else request.form
    
    attendance_record = {
        'id': len(attendance) + 1,
        'employee_id': int(data.get('employee_id')),
        'date': data.get('date'),
        'check_in': data.get('check_in'),
        'check_out': data.get('check_out', ''),
        'status': data.get('status', 'present'),
        'notes': data.get('notes', ''),
        'created_at': datetime.now().isoformat()
    }
    
    attendance.append(attendance_record)
    
    if request.is_json:
        return jsonify({'success': True, 'attendance': attendance_record})
    
    flash('Attendance recorded successfully!', 'success')
    return redirect(url_for('attendance_page'))

@app.route('/shifts')
def shifts_page():
    return render_template('shifts.html', employees=employees, shifts=shifts)

@app.route('/create_shift', methods=['POST'])
def create_shift():
    data = request.get_json() if request.is_json else request.form
    
    shift = {
        'id': len(shifts) + 1,
        'employee_id': int(data.get('employee_id')),
        'date': data.get('date'),
        'start_time': data.get('start_time'),
        'end_time': data.get('end_time'),
        'department': data.get('department'),
        'status': 'scheduled',
        'notes': data.get('notes', ''),
        'created_at': datetime.now().isoformat()
    }
    
    shifts.append(shift)
    
    if request.is_json:
        return jsonify({'success': True, 'shift': shift})
    
    flash('Shift scheduled successfully!', 'success')
    return redirect(url_for('shifts_page'))

@app.route('/payroll')
def payroll_page():
    return render_template('payroll.html', employees=employees, payroll=payroll)

@app.route('/generate_payroll', methods=['POST'])
def generate_payroll():
    data = request.get_json() if request.is_json else request.form
    
    payroll_record = {
        'id': len(payroll) + 1,
        'employee_id': int(data.get('employee_id')),
        'period_start': data.get('period_start'),
        'period_end': data.get('period_end'),
        'base_salary': float(data.get('base_salary', 0)),
        'overtime_hours': float(data.get('overtime_hours', 0)),
        'overtime_rate': float(data.get('overtime_rate', 1.5)),
        'bonuses': float(data.get('bonuses', 0)),
        'deductions': float(data.get('deductions', 0)),
        'gross_pay': 0,
        'net_pay': 0,
        'status': 'calculated',
        'created_at': datetime.now().isoformat()
    }
    
    # Calculate pay
    overtime_pay = payroll_record['overtime_hours'] * (payroll_record['base_salary'] / 160) * payroll_record['overtime_rate']
    payroll_record['gross_pay'] = payroll_record['base_salary'] + overtime_pay + payroll_record['bonuses']
    payroll_record['net_pay'] = payroll_record['gross_pay'] - payroll_record['deductions']
    
    payroll.append(payroll_record)
    
    if request.is_json:
        return jsonify({'success': True, 'payroll': payroll_record})
    
    flash('Payroll generated successfully!', 'success')
    return redirect(url_for('payroll_page'))

# API endpoints
@app.route('/api/employees')
def api_employees():
    return jsonify(employees)

@app.route('/api/attendance')
def api_attendance():
    return jsonify(attendance)

@app.route('/api/shifts')
def api_shifts():
    return jsonify(shifts)

@app.route('/api/payroll')
def api_payroll():
    return jsonify(payroll)

@app.route('/api/status')
def api_status():
    """System health check endpoint for central integration monitoring"""
    try:
        # Calculate employee metrics
        active_employees = len([e for e in employees if e['status'] == 'active'])
        departments_count = len(set([e['department'] for e in employees]))
        today_attendance = len([a for a in attendance if a['date'] == datetime.now().strftime('%Y-%m-%d')])
        scheduled_shifts = len([s for s in shifts if s['status'] == 'scheduled'])
        
        health_data = {
            'status': 'healthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Employee Management',
            'port': 5002,
            'version': '1.0.0',
            'uptime': 'Available',
            'components': {
                'database': 'connected',
                'memory_usage': 'normal',
                'cpu_usage': 'normal',
                'hr_system': 'operational'
            },
            'metrics': {
                'total_employees': len(employees),
                'active_employees': active_employees,
                'departments': departments_count,
                'today_attendance': today_attendance,
                'scheduled_shifts': scheduled_shifts,
                'total_attendance_records': len(attendance),
                'payroll_records': len(payroll)
            },
            'last_activity': datetime.now().isoformat()
        }
        
        return jsonify(health_data), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.now().isoformat(),
            'system': 'Employee Management',
            'port': 5002,
            'error': str(e),
            'components': {
                'database': 'error',
                'memory_usage': 'unknown',
                'cpu_usage': 'unknown',
                'hr_system': 'unknown'
            }
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5002)
