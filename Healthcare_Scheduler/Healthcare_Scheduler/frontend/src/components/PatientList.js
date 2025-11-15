import React, { useState, useEffect } from 'react';

function PatientList() {
  const [patients, setPatients] = useState([]);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://127.0.0.1:5000/patients')
      .then(response => {
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
      })
      .then(data => {
        setPatients(data);
        setLoading(false);
      })
      .catch(error => {
        setError(error);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <div className="container mt-5">Loading patients...</div>;
  }

  if (error) {
    return <div className="container mt-5 text-danger">Error: {error.message}</div>;
  }

  return (
    <div className="container mt-5">
      <h2 className="mb-4">Patients</h2>
      {patients.length === 0 ? (
        <p>No patients found.</p>
      ) : (
        <ul className="list-group">
          {patients.map(patient => (
            <li key={patient.id} className="list-group-item d-flex justify-content-between align-items-center">
              <div>
                <strong>Name:</strong> {patient.name} <br />
                <strong>Date of Birth:</strong> {patient.dob} <br />
                <strong>Contact:</strong> {patient.contact}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default PatientList;
