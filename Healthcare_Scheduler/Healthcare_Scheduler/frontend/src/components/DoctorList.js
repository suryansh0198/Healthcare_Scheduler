import React, { useState, useEffect } from 'react';

function DoctorList() {
  const [doctors, setDoctors] = useState([]);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://127.0.0.1:5000/doctors')
      .then(response => {
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
      })
      .then(data => {
        setDoctors(data);
        setLoading(false);
      })
      .catch(error => {
        setError(error);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <div className="container mt-5">Loading doctors...</div>;
  }

  if (error) {
    return <div className="container mt-5 text-danger">Error: {error.message}</div>;
  }

  return (
    <div className="container mt-5">
      <h2 className="mb-4">Doctors</h2>
      {doctors.length === 0 ? (
        <p>No doctors found.</p>
      ) : (
        <ul className="list-group">
          {doctors.map(doctor => (
            <li key={doctor.id} className="list-group-item d-flex justify-content-between align-items-center">
              <div>
                <strong>Name:</strong> {doctor.name} <br />
                <strong>Specialty:</strong> {doctor.specialty} <br />
                <strong>Contact:</strong> {doctor.contact}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default DoctorList;
