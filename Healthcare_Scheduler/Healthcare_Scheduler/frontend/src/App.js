import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import AppointmentList from './components/AppointmentList';
import PatientList from './components/PatientList';
import DoctorList from './components/DoctorList';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <nav className="navbar navbar-expand-lg navbar-dark bg-dark">
          <div className="container-fluid">
            <Link className="navbar-brand" to="/">Healthcare Scheduler</Link>
            <div className="collapse navbar-collapse" id="navbarNav">
              <ul className="navbar-nav">
                <li className="nav-item">
                  <Link className="nav-link" to="/appointments">Appointments</Link>
                </li>
                <li className="nav-item">
                  <Link className="nav-link" to="/patients">Patients</Link>
                </li>
                <li className="nav-item">
                  <Link className="nav-link" to="/doctors">Doctors</Link>
                </li>
              </ul>
            </div>
          </div>
        </nav>

        <div className="container mt-4">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/appointments" element={<AppointmentList />} />
            <Route path="/patients" element={<PatientList />} />
            <Route path="/doctors" element={<DoctorList />} />
          </Routes>
        </div>
      </div>
    </Router>
  );
}

function Home() {
  return (
    <div className="text-center">
      <h1 className="display-4">Welcome to Healthcare Scheduler</h1>
      <p className="lead">Use the navigation above to manage appointments, patients, and doctors.</p>
    </div>
  );
}

export default App;
