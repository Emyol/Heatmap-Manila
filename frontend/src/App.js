import React, { useState, useEffect } from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Navigation from "./components/Navigation";
import Dashboard from "./components/Dashboard";
import HeatMap from "./components/HeatMap";
import Settlements from "./components/Settlements";
import Analytics from "./components/Analytics";
import Predictions from "./components/Predictions";
import About from "./components/About";
import Footer from "./components/Footer";
import "bootstrap/dist/css/bootstrap.min.css";

function App() {
  const [settlements, setSettlements] = useState([]);
  const [heatData, setHeatData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Load initial data
    loadSettlements();
    loadHeatData();
  }, []);

  const loadSettlements = async () => {
    try {
      const response = await fetch("/api/settlements");
      const data = await response.json();
      if (data.success) {
        setSettlements(data.data);
      } else {
        setError("Failed to load settlements data");
      }
    } catch (err) {
      setError("Error loading settlements: " + err.message);
    }
  };

  const loadHeatData = async () => {
    try {
      const response = await fetch("/api/heatmap");
      const data = await response.json();
      if (data.success) {
        setHeatData(data);
      } else {
        setError("Failed to load heat data");
      }
      setLoading(false);
    } catch (err) {
      setError("Error loading heat data: " + err.message);
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div
        className="d-flex justify-content-center align-items-center"
        style={{ height: "100vh" }}
      >
        <div className="text-center">
          <div className="spinner-border text-primary" role="status">
            <span className="visually-hidden">Loading...</span>
          </div>
          <p className="mt-3">Loading Manila Heat Index Data...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mt-5">
        <div className="alert alert-danger" role="alert">
          <h4 className="alert-heading">Error Loading Application</h4>
          <p>{error}</p>
          <hr />
          <p className="mb-0">
            Please check your connection and try refreshing the page.
          </p>
        </div>
      </div>
    );
  }

  return (
    <Router>
      <div className="App">
        <Navigation />

        <main className="container-fluid px-0">
          <Routes>
            <Route
              path="/"
              element={
                <Dashboard
                  settlements={settlements}
                  heatData={heatData}
                  onRefresh={loadHeatData}
                />
              }
            />
            <Route
              path="/map"
              element={
                <HeatMap settlements={settlements} heatData={heatData} />
              }
            />
            <Route
              path="/settlements"
              element={
                <Settlements settlements={settlements} heatData={heatData} />
              }
            />
            <Route path="/analytics" element={<Analytics />} />
            <Route
              path="/predictions"
              element={<Predictions settlements={settlements} />}
            />
            <Route path="/about" element={<About />} />
          </Routes>
        </main>

        <Footer />
      </div>
    </Router>
  );
}

export default App;
