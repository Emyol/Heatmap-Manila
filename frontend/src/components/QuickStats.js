import React from "react";
import { Row, Col, Card } from "react-bootstrap";
import {
  FaThermometerHalf,
  FaUsers,
  FaExclamationTriangle,
  FaBuilding,
} from "react-icons/fa";

const QuickStats = ({ settlements, heatData, currentTemp, riskLevel }) => {
  const getStats = () => {
    const totalPopulation =
      settlements?.reduce((sum, s) => sum + (s.population || 0), 0) || 0;
    const highRiskCount =
      settlements?.filter((s) => s.vulnerability_score >= 8).length || 0;
    const settlementsCount = settlements?.length || 0;

    return {
      totalPopulation,
      highRiskCount,
      settlementsCount,
      currentTemp: currentTemp || 32,
    };
  };

  const stats = getStats();

  const StatCard = ({ icon, title, value, subtitle, variant = "primary" }) => (
    <Card className="h-100 border-0 shadow-sm">
      <Card.Body className="text-center">
        <div className={`text-${variant} mb-2`}>{icon}</div>
        <h4 className={`text-${variant} mb-1`}>{value}</h4>
        <h6 className="text-muted mb-0">{title}</h6>
        {subtitle && <small className="text-muted">{subtitle}</small>}
      </Card.Body>
    </Card>
  );

  const getRiskVariant = (risk) => {
    const variants = {
      normal: "success",
      caution: "warning",
      extreme_caution: "warning",
      danger: "danger",
      extreme_danger: "danger",
    };
    return variants[risk] || "secondary";
  };

  return (
    <Row>
      <Col md={3} className="mb-3">
        <StatCard
          icon={<FaThermometerHalf size={30} />}
          title="Current Temperature"
          value={`${stats.currentTemp.toFixed(1)}°C`}
          subtitle="Manila Average"
          variant={getRiskVariant(riskLevel)}
        />
      </Col>

      <Col md={3} className="mb-3">
        <StatCard
          icon={<FaUsers size={30} />}
          title="Total Population"
          value={stats.totalPopulation.toLocaleString()}
          subtitle="In monitored settlements"
          variant="info"
        />
      </Col>

      <Col md={3} className="mb-3">
        <StatCard
          icon={<FaExclamationTriangle size={30} />}
          title="High Risk Areas"
          value={stats.highRiskCount}
          subtitle={`Out of ${stats.settlementsCount} settlements`}
          variant="warning"
        />
      </Col>

      <Col md={3} className="mb-3">
        <StatCard
          icon={<FaBuilding size={30} />}
          title="Settlements Monitored"
          value={stats.settlementsCount}
          subtitle="Informal settlements"
          variant="secondary"
        />
      </Col>
    </Row>
  );
};

export default QuickStats;
