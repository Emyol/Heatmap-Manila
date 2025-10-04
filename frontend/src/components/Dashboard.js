import React, { useState, useEffect } from "react";
import { Row, Col, Card, Alert, Button, Spinner } from "react-bootstrap";
import {
  FaThermometerHalf,
  FaExclamationTriangle,
  FaUsers,
  FaSyncAlt,
} from "react-icons/fa";
import HeatMap from "./HeatMap";
import QuickStats from "./QuickStats";
import RecentAlerts from "./RecentAlerts";
import SettlementRiskCards from "./SettlementRiskCards";

const Dashboard = ({ settlements, heatData, onRefresh }) => {
  const [currentTemp, setCurrentTemp] = useState(null);
  const [riskLevel, setRiskLevel] = useState("normal");
  const [refreshing, setRefreshing] = useState(false);
  const [lastUpdated, setLastUpdated] = useState(new Date());

  useEffect(() => {
    if (heatData) {
      calculateCurrentStats();
    }
  }, [heatData]);

  const calculateCurrentStats = () => {
    if (!heatData?.heatmap_data?.grid_data) return;

    const gridData = heatData.heatmap_data.grid_data;
    let totalTemp = 0;
    let pointCount = 0;
    let maxRisk = 0;

    gridData.forEach((row) => {
      row.forEach((point) => {
        if (point.temperature) {
          totalTemp += point.temperature;
          pointCount++;
          if (point.heat_index > 37) maxRisk = Math.max(maxRisk, 4);
          else if (point.heat_index > 32) maxRisk = Math.max(maxRisk, 3);
          else if (point.heat_index > 27) maxRisk = Math.max(maxRisk, 2);
          else maxRisk = Math.max(maxRisk, 1);
        }
      });
    });

    const avgTemp = pointCount > 0 ? totalTemp / pointCount : 32;
    setCurrentTemp(avgTemp);

    const riskLevels = [
      "normal",
      "caution",
      "extreme_caution",
      "danger",
      "extreme_danger",
    ];
    setRiskLevel(riskLevels[maxRisk - 1] || "normal");
  };

  const handleRefresh = async () => {
    setRefreshing(true);
    await onRefresh();
    setLastUpdated(new Date());
    setRefreshing(false);
  };

  const getRiskColor = (risk) => {
    const colors = {
      normal: "success",
      caution: "warning",
      extreme_caution: "warning",
      danger: "danger",
      extreme_danger: "danger",
    };
    return colors[risk] || "secondary";
  };

  const getRiskText = (risk) => {
    const texts = {
      normal: "Normal Conditions",
      caution: "Heat Caution",
      extreme_caution: "Extreme Caution",
      danger: "Heat Danger",
      extreme_danger: "Extreme Danger",
    };
    return texts[risk] || "Unknown";
  };

  const getHighRiskSettlements = () => {
    return settlements?.filter((s) => s.vulnerability_score >= 8) || [];
  };

  return (
    <div className="dashboard p-4">
      {/* Header Section */}
      <Row className="mb-4">
        <Col>
          <div className="d-flex justify-content-between align-items-center">
            <div>
              <h1 className="display-4">
                <FaThermometerHalf className="me-3 text-primary" />
                Manila Heat Dashboard
              </h1>
              <p className="lead text-muted">
                Real-time heat index monitoring for informal settlements
              </p>
            </div>
            <div className="text-end">
              <Button
                variant="outline-primary"
                onClick={handleRefresh}
                disabled={refreshing}
                className="mb-2"
              >
                {refreshing ? (
                  <Spinner
                    as="span"
                    animation="border"
                    size="sm"
                    className="me-2"
                  />
                ) : (
                  <FaSyncAlt className="me-2" />
                )}
                Refresh Data
              </Button>
              <div className="small text-muted">
                Last updated: {lastUpdated.toLocaleTimeString()}
              </div>
            </div>
          </div>
        </Col>
      </Row>

      {/* Current Status Alert */}
      <Row className="mb-4">
        <Col>
          <Alert
            variant={getRiskColor(riskLevel)}
            className="d-flex align-items-center"
          >
            <FaExclamationTriangle className="me-3 fs-4" />
            <div className="flex-grow-1">
              <h5 className="mb-1">
                Current Heat Status: {getRiskText(riskLevel)}
              </h5>
              <p className="mb-0">
                Current average temperature:{" "}
                <strong>{currentTemp?.toFixed(1)}°C</strong>
                {riskLevel !== "normal" && (
                  <span className="ms-3">
                    <FaUsers className="me-1" />
                    Monitor vulnerable populations in informal settlements
                  </span>
                )}
              </p>
            </div>
          </Alert>
        </Col>
      </Row>

      {/* Quick Stats Row */}
      <Row className="mb-4">
        <Col>
          <QuickStats
            settlements={settlements}
            heatData={heatData}
            currentTemp={currentTemp}
            riskLevel={riskLevel}
          />
        </Col>
      </Row>

      {/* Main Content Grid */}
      <Row>
        {/* Heat Map Column */}
        <Col lg={8} className="mb-4">
          <Card className="h-100">
            <Card.Header>
              <h5 className="mb-0">
                <FaThermometerHalf className="me-2" />
                Live Heat Index Map
              </h5>
            </Card.Header>
            <Card.Body className="p-0">
              <div style={{ height: "500px" }}>
                <HeatMap
                  settlements={settlements}
                  heatData={heatData}
                  showSettlements={true}
                  interactive={true}
                />
              </div>
            </Card.Body>
          </Card>
        </Col>

        {/* Right Side Panel */}
        <Col lg={4}>
          {/* High Risk Settlements */}
          <Card className="mb-4">
            <Card.Header>
              <h6 className="mb-0">
                <FaExclamationTriangle className="me-2 text-danger" />
                High Risk Settlements
              </h6>
            </Card.Header>
            <Card.Body>
              <SettlementRiskCards
                settlements={getHighRiskSettlements()}
                showAll={false}
                maxItems={3}
              />
              {getHighRiskSettlements().length > 3 && (
                <div className="text-center mt-3">
                  <Button
                    variant="outline-primary"
                    size="sm"
                    href="/settlements"
                  >
                    View All Settlements
                  </Button>
                </div>
              )}
            </Card.Body>
          </Card>

          {/* Recent Alerts */}
          <Card>
            <Card.Header>
              <h6 className="mb-0">Recent Heat Alerts</h6>
            </Card.Header>
            <Card.Body>
              <RecentAlerts riskLevel={riskLevel} />
            </Card.Body>
          </Card>
        </Col>
      </Row>

      {/* NASA Data Attribution */}
      <Row className="mt-4">
        <Col>
          <Card className="bg-light">
            <Card.Body className="py-2">
              <div className="text-center small text-muted">
                <strong>Data Sources:</strong> NASA MODIS Land Surface
                Temperature (LST) • LANCE Near Real-Time Data • Manila Informal
                Settlement Mapping
                <br />
                <em>Built for NASA Space Hackathon 2025</em>
              </div>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </div>
  );
};

export default Dashboard;
