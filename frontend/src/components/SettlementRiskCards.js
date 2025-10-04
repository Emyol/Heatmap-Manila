import React from "react";
import { Card, Badge, ProgressBar } from "react-bootstrap";
import {
  FaUsers,
  FaThermometerHalf,
  FaExclamationTriangle,
} from "react-icons/fa";

const SettlementRiskCards = ({
  settlements,
  showAll = true,
  maxItems = null,
}) => {
  const getRiskColor = (score) => {
    if (score >= 9) return "danger";
    if (score >= 8) return "danger";
    if (score >= 6) return "warning";
    if (score >= 4) return "warning";
    return "success";
  };

  const getRiskText = (score) => {
    if (score >= 9) return "Critical Risk";
    if (score >= 8) return "High Risk";
    if (score >= 6) return "Medium Risk";
    if (score >= 4) return "Low-Medium Risk";
    return "Low Risk";
  };

  const displaySettlements = maxItems
    ? settlements.slice(0, maxItems)
    : settlements;

  if (!settlements || settlements.length === 0) {
    return (
      <div className="text-center text-muted py-3">
        <FaExclamationTriangle className="mb-2" size={24} />
        <p>No settlement data available</p>
      </div>
    );
  }

  return (
    <div>
      {displaySettlements.map((settlement) => (
        <Card key={settlement.id} className="mb-3 settlement-card">
          <Card.Body className="py-3">
            <div className="d-flex justify-content-between align-items-start mb-2">
              <h6 className="mb-0">{settlement.name}</h6>
              <Badge bg={getRiskColor(settlement.vulnerability_score)}>
                {getRiskText(settlement.vulnerability_score)}
              </Badge>
            </div>

            <div className="small text-muted mb-2">
              {settlement.description}
            </div>

            <div className="mb-3">
              <div className="d-flex justify-content-between small mb-1">
                <span>Vulnerability Score</span>
                <span>{settlement.vulnerability_score}/10</span>
              </div>
              <ProgressBar
                now={settlement.vulnerability_score * 10}
                variant={getRiskColor(settlement.vulnerability_score)}
                size="sm"
              />
            </div>

            <div className="row g-2 small">
              <div className="col-6">
                <div className="d-flex align-items-center">
                  <FaUsers className="me-1 text-muted" />
                  <span>
                    {settlement.population?.toLocaleString() || "Unknown"}
                  </span>
                </div>
              </div>
              <div className="col-6">
                <div className="d-flex align-items-center">
                  <FaThermometerHalf className="me-1 text-muted" />
                  <span>
                    {settlement.coordinates
                      ? `${settlement.coordinates.lat.toFixed(
                          3
                        )}, ${settlement.coordinates.lon.toFixed(3)}`
                      : "No coords"}
                  </span>
                </div>
              </div>
            </div>

            {settlement.primary_risk_factors &&
              settlement.primary_risk_factors.length > 0 && (
                <div className="mt-2">
                  <div className="small text-muted mb-1">
                    Primary Risk Factors:
                  </div>
                  <div className="d-flex flex-wrap gap-1">
                    {settlement.primary_risk_factors.map((factor, index) => (
                      <Badge
                        key={index}
                        bg="light"
                        text="dark"
                        className="small"
                      >
                        {factor}
                      </Badge>
                    ))}
                  </div>
                </div>
              )}
          </Card.Body>
        </Card>
      ))}

      {!showAll && settlements.length > displaySettlements.length && (
        <Card className="text-center bg-light">
          <Card.Body className="py-2">
            <small className="text-muted">
              {settlements.length - displaySettlements.length} more
              settlements...
            </small>
          </Card.Body>
        </Card>
      )}
    </div>
  );
};

export default SettlementRiskCards;
