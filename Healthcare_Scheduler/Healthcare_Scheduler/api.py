from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app) # Enable CORS for all routes

DATABASE = 'healthcare.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return "Healthcare Scheduler API"

@app.route('/appointments', methods=['GET', 'POST'])
def appointments():
    conn = get_db_connection()
    if request.method == 'POST':
        new_appointment = request.get_json()
        patient_id = new_appointment['patient_id']
        doctor_id = new_appointment['doctor_id']
        date = new_appointment['date']
        time = new_appointment['time']
        description = new_appointment.get('description', '')

        cursor = conn.execute(
            'INSERT INTO appointments (patient_id, doctor_id, date, time, description) VALUES (?, ?, ?, ?, ?)',
            (patient_id, doctor_id, date, time, description)
        )
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        return jsonify({'id': new_id, 'message': 'Appointment created successfully'}), 201
    else: # GET request
        appointments = conn.execute('SELECT * FROM appointments').fetchall()
        conn.close()
        return jsonify([dict(appointment) for appointment in appointments])

@app.route('/appointments/<int:appointment_id>', methods=['GET', 'PUT', 'DELETE'])
def appointment_detail(appointment_id):
    conn = get_db_connection()
    if request.method == 'GET':
        appointment = conn.execute('SELECT * FROM appointments WHERE id = ?', (appointment_id,)).fetchone()
        conn.close()
        if appointment:
            return jsonify(dict(appointment))
        return jsonify({'message': 'Appointment not found'}), 404

    elif request.method == 'PUT':
        appointment_data = request.get_json()
        patient_id = appointment_data['patient_id']
        doctor_id = appointment_data['doctor_id']
        date = appointment_data['date']
        time = appointment_data['time']
        description = appointment_data.get('description', '')

        conn.execute(
            'UPDATE appointments SET patient_id = ?, doctor_id = ?, date = ?, time = ?, description = ? WHERE id = ?',
            (patient_id, doctor_id, date, time, description, appointment_id)
        )
        conn.commit()
        conn.close()
        return jsonify({'message': 'Appointment updated successfully'})

    elif request.method == 'DELETE':
        conn.execute('DELETE FROM appointments WHERE id = ?', (appointment_id,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Appointment deleted successfully'})

@app.route('/patients', methods=['GET', 'POST'])
def patients():
    conn = get_db_connection()
    if request.method == 'POST':
        new_patient = request.get_json()
        name = new_patient['name']
        dob = new_patient['dob']
        contact = new_patient['contact']

        cursor = conn.execute(
            'INSERT INTO patients (name, dob, contact) VALUES (?, ?, ?)',
            (name, dob, contact)
        )
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        return jsonify({'id': new_id, 'message': 'Patient created successfully'}), 201
    else: # GET request
        patients = conn.execute('SELECT * FROM patients').fetchall()
        conn.close()
        return jsonify([dict(patient) for patient in patients])

@app.route('/doctors', methods=['GET', 'POST'])
def doctors():
    conn = get_db_connection()
    if request.method == 'POST':
        new_doctor = request.get_json()
        name = new_doctor['name']
        specialty = new_doctor['specialty']
        contact = new_doctor['contact']

        cursor = conn.execute(
            'INSERT INTO doctors (name, specialty, contact) VALUES (?, ?, ?)',
            (name, specialty, contact)
        )
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        return jsonify({'id': new_id, 'message': 'Doctor created successfully'}), 201
    else: # GET request
        doctors = conn.execute('SELECT * FROM doctors').fetchall()
        conn.close()
        return jsonify([dict(doctor) for doctor in doctors])

if __name__ == '__main__':
    app.run(debug=True)
