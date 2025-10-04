import React from "react";
import { Container, Row, Col, Card } from "react-bootstrap";
import SettlementRiskCards from "./SettlementRiskCards";

const Settlements = ({ settlements, heatData }) => {
  return (
    <Container fluid className="py-4">
      <Row>
        <Col>
          <h2 className="mb-4">Manila Informal Settlements</h2>
          <p className="lead text-muted mb-4">
            Monitoring heat risk across {settlements?.length || 0} informal
            settlements in Manila City
          </p>
        </Col>
      </Row>

      <Row>
        <Col lg={8}>
          <SettlementRiskCards settlements={settlements} showAll={true} />
        </Col>

        <Col lg={4}>
          <Card>
            <Card.Header>
              <h6 className="mb-0">Settlement Overview</h6>
            </Card.Header>
            <Card.Body>
              <div className="text-center">
                <h4>{settlements?.length || 0}</h4>
                <p className="text-muted">Total Settlements</p>
              </div>

              <hr />

              <div className="small">
                <p>
                  <strong>High Risk:</strong>{" "}
                  {settlements?.filter((s) => s.vulnerability_score >= 8)
                    .length || 0}
                </p>
                <p>
                  <strong>Medium Risk:</strong>{" "}
                  {settlements?.filter(
                    (s) =>
                      s.vulnerability_score >= 6 && s.vulnerability_score < 8
                  ).length || 0}
                </p>
                <p>
                  <strong>Low Risk:</strong>{" "}
                  {settlements?.filter((s) => s.vulnerability_score < 6)
                    .length || 0}
                </p>
              </div>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
};

export default Settlements;
