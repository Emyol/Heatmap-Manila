import React from "react";
import { Container, Row, Col, Card, Badge } from "react-bootstrap";
import {
  FaRocket,
  FaSatellite,
  FaBrain,
  FaGithub,
  FaLinkedin,
} from "react-icons/fa";

const About = () => {
  return (
    <Container fluid className="py-4">
      <Row>
        <Col lg={8} className="mx-auto">
          <div className="text-center mb-5">
            <h1 className="display-4 mb-3">Manila Heat Index Analyzer</h1>
            <p className="lead">NASA Space Hackathon 2025 Project</p>
            <Badge bg="primary" className="fs-6 px-3 py-2">
              <FaRocket className="me-2" />
              Built for NASA Space Hackathon
            </Badge>
          </div>

          <Row>
            <Col md={6} className="mb-4">
              <Card className="h-100">
                <Card.Body>
                  <h5>
                    <FaSatellite className="me-2 text-primary" />
                    Project Overview
                  </h5>
                  <p>
                    This web application analyzes heat index patterns in
                    informal settlements in Manila City, Philippines using NASA
                    satellite data and machine learning to provide heat risk
                    predictions and mitigation recommendations.
                  </p>
                  <p>
                    The goal is to help vulnerable communities prepare for and
                    respond to extreme heat events through data-driven insights
                    and actionable recommendations.
                  </p>
                </Card.Body>
              </Card>
            </Col>

            <Col md={6} className="mb-4">
              <Card className="h-100">
                <Card.Body>
                  <h5>
                    <FaBrain className="me-2 text-success" />
                    Key Features
                  </h5>
                  <ul>
                    <li>Real-time heat index visualization</li>
                    <li>Interactive heatmaps focused on settlements</li>
                    <li>ML-powered heat risk predictions</li>
                    <li>Targeted mitigation recommendations</li>
                    <li>Settlement vulnerability assessments</li>
                    <li>Community alert systems</li>
                  </ul>
                </Card.Body>
              </Card>
            </Col>
          </Row>

          <Row>
            <Col md={6} className="mb-4">
              <Card className="h-100">
                <Card.Header>
                  <h6 className="mb-0">Data Sources</h6>
                </Card.Header>
                <Card.Body>
                  <ul className="list-unstyled">
                    <li className="mb-2">
                      <strong>NASA Worldview:</strong>
                      <br />
                      <small className="text-muted">
                        MODIS Land Surface Temperature (MOD11/MYD11)
                      </small>
                    </li>
                    <li className="mb-2">
                      <strong>LANCE NRT Data:</strong>
                      <br />
                      <small className="text-muted">
                        Near real-time satellite observations (3-hour latency)
                      </small>
                    </li>
                    <li className="mb-2">
                      <strong>Settlement Mapping:</strong>
                      <br />
                      <small className="text-muted">
                        Informal settlement coordinates and demographics
                      </small>
                    </li>
                  </ul>
                </Card.Body>
              </Card>
            </Col>

            <Col md={6} className="mb-4">
              <Card className="h-100">
                <Card.Header>
                  <h6 className="mb-0">Technologies Used</h6>
                </Card.Header>
                <Card.Body>
                  <div className="row">
                    <div className="col-6">
                      <strong>Backend:</strong>
                      <ul className="small">
                        <li>Python Flask</li>
                        <li>Pandas & NumPy</li>
                        <li>Scikit-learn</li>
                        <li>NASA APIs</li>
                      </ul>
                    </div>
                    <div className="col-6">
                      <strong>Frontend:</strong>
                      <ul className="small">
                        <li>React.js</li>
                        <li>Leaflet.js</li>
                        <li>Bootstrap</li>
                        <li>Chart.js</li>
                      </ul>
                    </div>
                  </div>
                </Card.Body>
              </Card>
            </Col>
          </Row>

          <Row>
            <Col className="mb-4">
              <Card>
                <Card.Header>
                  <h6 className="mb-0">Machine Learning Models</h6>
                </Card.Header>
                <Card.Body>
                  <Row>
                    <Col md={4}>
                      <h6 className="text-primary">Temperature Prediction</h6>
                      <p className="small">
                        Random Forest Regressor trained on historical satellite
                        data to predict future temperature patterns.
                      </p>
                    </Col>
                    <Col md={4}>
                      <h6 className="text-success">Risk Classification</h6>
                      <p className="small">
                        Gradient Boosting Classifier for categorizing heat risk
                        levels based on temperature and settlement
                        characteristics.
                      </p>
                    </Col>
                    <Col md={4}>
                      <h6 className="text-warning">Recommendation Engine</h6>
                      <p className="small">
                        AI-powered system generating contextual mitigation
                        strategies based on predicted risks and community
                        vulnerabilities.
                      </p>
                    </Col>
                  </Row>
                </Card.Body>
              </Card>
            </Col>
          </Row>

          <Row>
            <Col className="mb-4">
              <Card>
                <Card.Header>
                  <h6 className="mb-0">Impact & Applications</h6>
                </Card.Header>
                <Card.Body>
                  <Row>
                    <Col md={6}>
                      <h6>Urban Planning</h6>
                      <p className="small">
                        Helps city planners identify areas requiring heat
                        mitigation infrastructure and prioritize interventions.
                      </p>
                    </Col>
                    <Col md={6}>
                      <h6>Community Health</h6>
                      <p className="small">
                        Enables early warning systems and targeted health
                        interventions for vulnerable populations.
                      </p>
                    </Col>
                    <Col md={6}>
                      <h6>Climate Adaptation</h6>
                      <p className="small">
                        Supports climate resilience planning and adaptation
                        strategies for informal settlements.
                      </p>
                    </Col>
                    <Col md={6}>
                      <h6>Resource Allocation</h6>
                      <p className="small">
                        Optimizes deployment of cooling centers, water
                        distribution, and emergency response resources.
                      </p>
                    </Col>
                  </Row>
                </Card.Body>
              </Card>
            </Col>
          </Row>

          <Row>
            <Col className="text-center">
              <Card className="bg-primary text-white">
                <Card.Body>
                  <h5>Built for NASA Space Hackathon 2025</h5>
                  <p className="mb-3">
                    Demonstrating the power of satellite data and machine
                    learning for addressing climate challenges in vulnerable
                    communities.
                  </p>
                  <div className="d-flex justify-content-center gap-3">
                    <a
                      href="https://github.com"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-white"
                    >
                      <FaGithub size={24} />
                    </a>
                    <a
                      href="https://linkedin.com"
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-white"
                    >
                      <FaLinkedin size={24} />
                    </a>
                  </div>
                </Card.Body>
              </Card>
            </Col>
          </Row>
        </Col>
      </Row>
    </Container>
  );
};

export default About;
