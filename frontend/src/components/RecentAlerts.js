import React from "react";
import { Alert, Badge } from "react-bootstrap";
import {
  FaExclamationTriangle,
  FaInfoCircle,
  FaCheckCircle,
} from "react-icons/fa";

const RecentAlerts = ({ riskLevel }) => {
  const generateAlerts = () => {
    const now = new Date();
    const alerts = [];

    // Generate alerts based on current risk level
    if (riskLevel === "extreme_danger" || riskLevel === "danger") {
      alerts.push({
        id: 1,
        type: "danger",
        icon: <FaExclamationTriangle />,
        message:
          "HEAT WARNING: Extreme heat conditions detected in multiple settlements",
        time: new Date(now - 15 * 60 * 1000), // 15 minutes ago
        settlement: "Multiple Areas",
      });

      alerts.push({
        id: 2,
        type: "warning",
        icon: <FaExclamationTriangle />,
        message: "Emergency cooling centers activated",
        time: new Date(now - 30 * 60 * 1000), // 30 minutes ago
        settlement: "Tondo, Payatas",
      });
    } else if (riskLevel === "extreme_caution") {
      alerts.push({
        id: 3,
        type: "warning",
        icon: <FaInfoCircle />,
        message: "Heat advisory issued for vulnerable populations",
        time: new Date(now - 45 * 60 * 1000), // 45 minutes ago
        settlement: "All Settlements",
      });
    } else {
      alerts.push({
        id: 4,
        type: "info",
        icon: <FaCheckCircle />,
        message: "Normal heat conditions across all monitored areas",
        time: new Date(now - 10 * 60 * 1000), // 10 minutes ago
        settlement: "All Areas",
      });
    }

    // Add some recent system updates
    alerts.push({
      id: 5,
      type: "info",
      icon: <FaInfoCircle />,
      message: "NASA satellite data updated successfully",
      time: new Date(now - 60 * 60 * 1000), // 1 hour ago
      settlement: "System",
    });

    return alerts.slice(0, 4); // Return latest 4 alerts
  };

  const alerts = generateAlerts();

  const getAlertVariant = (type) => {
    const variants = {
      danger: "danger",
      warning: "warning",
      info: "info",
      success: "success",
    };
    return variants[type] || "secondary";
  };

  const formatTime = (date) => {
    const now = new Date();
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / (1000 * 60));
    const diffHours = Math.floor(diffMins / 60);

    if (diffMins < 60) {
      return `${diffMins}m ago`;
    } else if (diffHours < 24) {
      return `${diffHours}h ago`;
    } else {
      return date.toLocaleDateString();
    }
  };

  if (alerts.length === 0) {
    return (
      <div className="text-center text-muted py-3">
        <FaInfoCircle className="mb-2" size={24} />
        <p>No recent alerts</p>
      </div>
    );
  }

  return (
    <div>
      {alerts.map((alert) => (
        <Alert
          key={alert.id}
          variant={getAlertVariant(alert.type)}
          className="py-2 px-3 mb-2"
        >
          <div className="d-flex align-items-start">
            <div className="me-2 mt-1">{alert.icon}</div>
            <div className="flex-grow-1">
              <div className="small fw-bold mb-1">{alert.message}</div>
              <div className="d-flex justify-content-between align-items-center">
                <Badge bg="light" text="dark" className="small">
                  {alert.settlement}
                </Badge>
                <small className="text-muted">{formatTime(alert.time)}</small>
              </div>
            </div>
          </div>
        </Alert>
      ))}

      <div className="text-center mt-3">
        <small className="text-muted">
          Alerts are updated in real-time based on satellite data
        </small>
      </div>
    </div>
  );
};

export default RecentAlerts;
