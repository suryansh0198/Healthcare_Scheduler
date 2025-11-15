import React, { useState, useEffect } from 'react';

function AppointmentList() {
  const [appointments, setAppointments] = useState([]);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://127.0.0.1:5000/appointments')
      .then(response => {
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
      })
      .then(data => {
        setAppointments(data);
        setLoading(false);
      })
      .catch(error => {
        setError(error);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <div className="container mt-5">Loading appointments...</div>;
  }

  if (error) {
    return <div className="container mt-5 text-danger">Error: {error.message}</div>;
  }

  return (
    <div className="container mt-5">
      <h2 className="mb-4">Appointments</h2>
      {appointments.length === 0 ? (
        <p>No appointments found.</p>
      ) : (
        <ul className="list-group">
          {appointments.map(appointment => (
            <li key={appointment.id} className="list-group-item d-flex justify-content-between align-items-center">
              <div>
                <strong>Patient ID:</strong> {appointment.patient_id} <br />
                <strong>Doctor ID:</strong> {appointment.doctor_id} <br />
                <strong>Date:</strong> {appointment.date} <br />
                <strong>Time:</strong> {appointment.time} <br />
                <strong>Description:</strong> {appointment.description}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default AppointmentList;
