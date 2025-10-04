import React, { useState } from "react";
import {
  Container,
  Row,
  Col,
  Card,
  Button,
  Form,
  Alert,
  Spinner,
} from "react-bootstrap";
import {
  FaBrain,
  FaChartLine,
  FaExclamationTriangle,
  FaLightbulb,
} from "react-icons/fa";

const Predictions = ({ settlements }) => {
  const [selectedSettlement, setSelectedSettlement] = useState("");
  const [predictions, setPredictions] = useState([]);
  const [recommendations, setRecommendations] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [forecastDays, setForecastDays] = useState(7);

  const handleGetPredictions = async () => {
    if (!selectedSettlement) {
      setError("Please select a settlement");
      return;
    }

    setLoading(true);
    setError(null);

    try {
      console.log(
        "Fetching predictions for:",
        selectedSettlement,
        "days:",
        forecastDays
      );
      const response = await fetch(
        `/api/predictions?settlement_id=${selectedSettlement}&days=${forecastDays}`
      );
      const data = await response.json();

      console.log("Received data:", data);

      if (data.success) {
        console.log("Predictions:", data.predictions);
        console.log("Recommendations:", data.recommendations);
        setPredictions(Array.isArray(data.predictions) ? data.predictions : []);
        setRecommendations(data.recommendations);
      } else {
        setError(data.error || "Failed to generate predictions");
        setPredictions([]);
      }
    } catch (err) {
      console.error("Error fetching predictions:", err);
      setError("Error: " + err.message);
      setPredictions([]);
    } finally {
      setLoading(false);
    }
  };

  const getPriorityColor = (priority) => {
    const colors = {
      CRITICAL: "danger",
      HIGH: "warning",
      MEDIUM: "info",
      LOW: "secondary",
    };
    return colors[priority] || "secondary";
  };

  const getRiskColor = (riskLevel) => {
    const colors = {
      extreme_danger: "danger",
      danger: "danger",
      extreme_caution: "warning",
      caution: "warning",
      normal: "success",
    };
    return colors[riskLevel] || "secondary";
  };

  return (
    <Container fluid className="py-4">
      <Row>
        <Col>
          <h2 className="mb-4">
            <FaBrain className="me-2" />
            ML Heat Risk Predictions
          </h2>
          <p className="lead text-muted mb-4">
            AI-powered heat risk forecasting and mitigation recommendations for
            informal settlements
          </p>
        </Col>
      </Row>

      {/* Input Controls */}
      <Row className="mb-4">
        <Col md={8}>
          <Card>
            <Card.Body>
              <Row>
                <Col md={6}>
                  <Form.Group className="mb-3">
                    <Form.Label>Select Settlement</Form.Label>
                    <Form.Select
                      value={selectedSettlement}
                      onChange={(e) => setSelectedSettlement(e.target.value)}
                    >
                      <option value="">Choose a settlement...</option>
                      {settlements?.map((settlement) => (
                        <option key={settlement.id} value={settlement.id}>
                          {settlement.name} (Risk:{" "}
                          {settlement.vulnerability_score}/10)
                        </option>
                      ))}
                    </Form.Select>
                  </Form.Group>
                </Col>

                <Col md={3}>
                  <Form.Group className="mb-3">
                    <Form.Label>Forecast Days</Form.Label>
                    <Form.Select
                      value={forecastDays}
                      onChange={(e) =>
                        setForecastDays(parseInt(e.target.value))
                      }
                    >
                      <option value={3}>3 days</option>
                      <option value={7}>7 days</option>
                      <option value={14}>14 days</option>
                    </Form.Select>
                  </Form.Group>
                </Col>

                <Col md={3}>
                  <Form.Group className="mb-3">
                    <Form.Label>&nbsp;</Form.Label>
                    <div>
                      <Button
                        variant="primary"
                        onClick={handleGetPredictions}
                        disabled={loading || !selectedSettlement}
                        className="w-100"
                      >
                        {loading ? (
                          <>
                            <Spinner
                              as="span"
                              animation="border"
                              size="sm"
                              className="me-2"
                            />
                            Analyzing...
                          </>
                        ) : (
                          <>
                            <FaChartLine className="me-2" />
                            Generate Predictions
                          </>
                        )}
                      </Button>
                    </div>
                  </Form.Group>
                </Col>
              </Row>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {/* Error Display */}
      {error && (
        <Row className="mb-4">
          <Col>
            <Alert variant="danger">
              <FaExclamationTriangle className="me-2" />
              {error}
            </Alert>
          </Col>
        </Row>
      )}

      {/* Loading Display */}
      {loading && (
        <Row className="mb-4">
          <Col>
            <Alert variant="info">
              <Spinner animation="border" size="sm" className="me-2" />
              Analyzing data and generating predictions... This may take a few
              moments.
            </Alert>
          </Col>
        </Row>
      )}

      {/* No Results Message */}
      {!loading && !error && predictions.length === 0 && selectedSettlement && (
        <Row className="mb-4">
          <Col>
            <Alert variant="warning">
              <FaExclamationTriangle className="me-2" />
              No predictions generated yet. Click "Generate Predictions" to get
              started.
            </Alert>
          </Col>
        </Row>
      )}

      {/* Predictions Results */}
      {predictions && predictions.length > 0 && (
        <Row>
          {/* Temperature Predictions */}
          <Col lg={8} className="mb-4">
            <Card>
              <Card.Header>
                <h5 className="mb-0">
                  <FaChartLine className="me-2" />
                  Temperature & Risk Forecast
                </h5>
              </Card.Header>
              <Card.Body>
                <div className="table-responsive">
                  <table className="table table-sm">
                    <thead>
                      <tr>
                        <th>Date</th>
                        <th>Temperature</th>
                        <th>Heat Index</th>
                        <th>Risk Level</th>
                        <th>Confidence</th>
                      </tr>
                    </thead>
                    <tbody>
                      {predictions.map((pred, index) => (
                        <tr key={index}>
                          <td>{new Date(pred.date).toLocaleDateString()}</td>
                          <td>
                            <span className="fw-bold">
                              {pred.predicted_temperature}°C
                            </span>
                          </td>
                          <td>
                            <span className="fw-bold text-warning">
                              {pred.predicted_heat_index}°C
                            </span>
                          </td>
                          <td>
                            <span
                              className={`badge bg-${getRiskColor(
                                pred.risk_level
                              )}`}
                            >
                              {pred.risk_level.replace("_", " ")}
                            </span>
                          </td>
                          <td>
                            <div className="d-flex align-items-center">
                              <div
                                className="progress me-2"
                                style={{ width: "60px", height: "8px" }}
                              >
                                <div
                                  className="progress-bar bg-info"
                                  style={{ width: `${pred.confidence * 100}%` }}
                                ></div>
                              </div>
                              <small>
                                {Math.round(pred.confidence * 100)}%
                              </small>
                            </div>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </Card.Body>
            </Card>
          </Col>

          {/* Recommendations */}
          <Col lg={4}>
            {recommendations && (
              <Card>
                <Card.Header>
                  <h6 className="mb-0">
                    <FaLightbulb className="me-2" />
                    AI Recommendations
                  </h6>
                </Card.Header>
                <Card.Body>
                  {/* Priority Level */}
                  <div className="mb-3">
                    <div className="d-flex justify-content-between align-items-center">
                      <strong>Priority Level:</strong>
                      <span
                        className={`badge bg-${getPriorityColor(
                          recommendations.priority_level
                        )}`}
                      >
                        {recommendations.priority_level}
                      </span>
                    </div>
                  </div>

                  {/* Immediate Actions */}
                  {recommendations.immediate_actions &&
                    recommendations.immediate_actions.length > 0 && (
                      <div className="mb-3">
                        <h6 className="text-danger">Immediate Actions</h6>
                        {recommendations.immediate_actions.map(
                          (action, index) => (
                            <div
                              key={index}
                              className="recommendation-card priority-critical"
                            >
                              <div className="fw-bold small">
                                {action.action}
                              </div>
                              <div className="d-flex justify-content-between small text-muted">
                                <span>Priority: {action.priority}</span>
                                <span>{action.timeframe}</span>
                              </div>
                            </div>
                          )
                        )}
                      </div>
                    )}

                  {/* Short Term Actions */}
                  {recommendations.short_term_actions &&
                    recommendations.short_term_actions.length > 0 && (
                      <div className="mb-3">
                        <h6 className="text-warning">Short Term (1-7 days)</h6>
                        {recommendations.short_term_actions.map(
                          (action, index) => (
                            <div
                              key={index}
                              className="recommendation-card priority-high"
                            >
                              <div className="fw-bold small">
                                {action.action}
                              </div>
                              <div className="d-flex justify-content-between small text-muted">
                                <span>Priority: {action.priority}</span>
                                <span>{action.timeframe}</span>
                              </div>
                            </div>
                          )
                        )}
                      </div>
                    )}

                  {/* Community Alerts */}
                  {recommendations.community_alerts &&
                    recommendations.community_alerts.length > 0 && (
                      <div className="mb-3">
                        <h6 className="text-info">Community Alerts</h6>
                        {recommendations.community_alerts.map(
                          (alert, index) => (
                            <Alert
                              key={index}
                              variant={
                                alert.level === "URGENT" ? "danger" : "warning"
                              }
                              className="py-2"
                            >
                              <div className="small">
                                <strong>{alert.date}:</strong> {alert.message}
                              </div>
                            </Alert>
                          )
                        )}
                      </div>
                    )}

                  {/* Resource Requirements */}
                  {recommendations.resource_requirements && (
                    <div>
                      <h6 className="text-secondary">Resource Requirements</h6>
                      <div className="small">
                        <p>
                          <strong>Cooling Centers:</strong>{" "}
                          {
                            recommendations.resource_requirements
                              .cooling_centers
                          }
                        </p>
                        <p>
                          <strong>Water (L/day):</strong>{" "}
                          {recommendations.resource_requirements.water_liters_per_day?.toLocaleString()}
                        </p>
                        <p>
                          <strong>Health Personnel:</strong>{" "}
                          {
                            recommendations.resource_requirements
                              .health_personnel
                          }
                        </p>
                      </div>
                    </div>
                  )}
                </Card.Body>
              </Card>
            )}
          </Col>
        </Row>
      )}

      {/* Model Information */}
      {predictions && predictions.length > 0 && (
        <Row className="mt-4">
          <Col>
            <Card className="bg-light">
              <Card.Body className="py-2">
                <div className="text-center small text-muted">
                  <strong>ML Models:</strong> Random Forest Temperature
                  Prediction • Gradient Boosting Risk Classification •
                  Historical Pattern Analysis • Urban Heat Island Modeling
                  <br />
                  <em>
                    Predictions based on NASA satellite data, settlement
                    characteristics, and climate patterns
                  </em>
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>
      )}
    </Container>
  );
};

export default Predictions;
