import React, { useEffect, useRef, useState } from "react";
import { Card, Button, ButtonGroup, Form } from "react-bootstrap";
import L from "leaflet";
import "leaflet/dist/leaflet.css";

// Fix for default markers in react-leaflet
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon-2x.png",
  iconUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-icon.png",
  shadowUrl:
    "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.7.1/images/marker-shadow.png",
});

const HeatMap = ({
  settlements,
  heatData,
  showSettlements = true,
  interactive = true,
}) => {
  const mapRef = useRef(null);
  const mapInstanceRef = useRef(null);
  const heatLayerRef = useRef(null);
  const markersRef = useRef([]);

  const [mapType, setMapType] = useState("heat");
  const [selectedSettlement, setSelectedSettlement] = useState(null);

  // Manila bounds
  const manilaCenter = [14.5995, 120.9842];
  const manilaBounds = [
    [14.4208, 120.7842], // Southwest
    [14.7608, 121.1508], // Northeast
  ];

  useEffect(() => {
    if (mapRef.current && !mapInstanceRef.current) {
      initializeMap();
    }

    return () => {
      if (mapInstanceRef.current) {
        mapInstanceRef.current.remove();
        mapInstanceRef.current = null;
      }
    };
  }, []);

  useEffect(() => {
    if (mapInstanceRef.current && heatData) {
      updateHeatLayer();
    }
  }, [heatData, mapType]);

  useEffect(() => {
    if (mapInstanceRef.current && settlements && showSettlements) {
      updateSettlementMarkers();
    }
  }, [settlements, showSettlements]);

  const initializeMap = () => {
    const map = L.map(mapRef.current, {
      center: manilaCenter,
      zoom: 11,
      maxBounds: manilaBounds,
      maxBoundsViscosity: 1.0,
    });

    // Add base tile layer
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: "© OpenStreetMap contributors",
      maxZoom: 18,
    }).addTo(map);

    // Add a satellite layer option
    const satelliteLayer = L.tileLayer(
      "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
      {
        attribution: "Tiles © Esri",
      }
    );

    // Layer control
    const baseMaps = {
      "Street Map": L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
          attribution: "© OpenStreetMap contributors",
        }
      ),
      Satellite: satelliteLayer,
    };

    if (interactive) {
      L.control.layers(baseMaps).addTo(map);
    }

    mapInstanceRef.current = map;
  };

  const updateHeatLayer = () => {
    if (!heatData?.heatmap_data?.grid_data) return;

    // Remove existing heat layer
    if (heatLayerRef.current) {
      mapInstanceRef.current.removeLayer(heatLayerRef.current);
    }

    const gridData = heatData.heatmap_data.grid_data;
    const heatPoints = [];

    gridData.forEach((row) => {
      row.forEach((point) => {
        if (point.lat && point.lon && point.temperature) {
          let intensity;
          if (mapType === "heat") {
            // Heat intensity based on temperature
            intensity = Math.min(1, Math.max(0, (point.temperature - 25) / 15));
          } else {
            // Risk intensity based on heat index
            const heatIndex = point.heat_index || point.temperature + 2;
            if (heatIndex >= 37) intensity = 1.0;
            else if (heatIndex >= 32) intensity = 0.8;
            else if (heatIndex >= 27) intensity = 0.6;
            else intensity = 0.3;
          }

          heatPoints.push([point.lat, point.lon, intensity]);
        }
      });
    });

    if (heatPoints.length > 0 && window.L.heatLayer) {
      const heatOptions = {
        radius: 25,
        blur: 15,
        maxZoom: 17,
        gradient:
          mapType === "heat"
            ? {
                0.0: "blue",
                0.3: "cyan",
                0.5: "lime",
                0.7: "yellow",
                1.0: "red",
              }
            : {
                0.0: "green",
                0.4: "yellow",
                0.6: "orange",
                0.8: "red",
                1.0: "darkred",
              },
      };

      heatLayerRef.current = L.heatLayer(heatPoints, heatOptions);
      heatLayerRef.current.addTo(mapInstanceRef.current);
    }
  };

  const updateSettlementMarkers = () => {
    // Clear existing markers
    markersRef.current.forEach((marker) => {
      mapInstanceRef.current.removeLayer(marker);
    });
    markersRef.current = [];

    if (!settlements) return;

    settlements.forEach((settlement) => {
      const riskColor = getRiskColor(settlement.vulnerability_score);

      // Create custom icon based on risk level
      const icon = L.divIcon({
        className: "settlement-marker",
        html: `<div style="
          background-color: ${riskColor};
          width: 20px;
          height: 20px;
          border-radius: 50%;
          border: 2px solid white;
          box-shadow: 0 2px 4px rgba(0,0,0,0.3);
        "></div>`,
        iconSize: [20, 20],
        iconAnchor: [10, 10],
      });

      const marker = L.marker(
        [settlement.coordinates.lat, settlement.coordinates.lon],
        { icon }
      );

      // Add popup with settlement information
      const popupContent = `
        <div style="min-width: 200px;">
          <h6>${settlement.name}</h6>
          <p><strong>Population:</strong> ${
            settlement.population?.toLocaleString() || "Unknown"
          }</p>
          <p><strong>Vulnerability Score:</strong> ${
            settlement.vulnerability_score
          }/10</p>
          <p><strong>Primary Risk Factors:</strong></p>
          <ul>
            ${(settlement.primary_risk_factors || [])
              .map((factor) => `<li>${factor}</li>`)
              .join("")}
          </ul>
        </div>
      `;

      marker.bindPopup(popupContent);

      if (interactive) {
        marker.on("click", () => {
          setSelectedSettlement(settlement);
        });
      }

      marker.addTo(mapInstanceRef.current);
      markersRef.current.push(marker);
    });
  };

  const getRiskColor = (vulnerabilityScore) => {
    if (vulnerabilityScore >= 9) return "#721c24"; // Extreme danger
    if (vulnerabilityScore >= 8) return "#dc3545"; // Danger
    if (vulnerabilityScore >= 6) return "#fd7e14"; // Extreme caution
    if (vulnerabilityScore >= 4) return "#ffc107"; // Caution
    return "#28a745"; // Normal
  };

  const zoomToSettlement = (settlement) => {
    if (mapInstanceRef.current && settlement) {
      mapInstanceRef.current.setView(
        [settlement.coordinates.lat, settlement.coordinates.lon],
        14
      );
      setSelectedSettlement(settlement);
    }
  };

  return (
    <div className="heat-map-container">
      {interactive && (
        <div
          className="position-absolute top-0 start-0 m-3"
          style={{ zIndex: 1000 }}
        >
          <Card>
            <Card.Body className="p-2">
              <div className="mb-2">
                <ButtonGroup size="sm">
                  <Button
                    variant={mapType === "heat" ? "primary" : "outline-primary"}
                    onClick={() => setMapType("heat")}
                  >
                    Temperature
                  </Button>
                  <Button
                    variant={mapType === "risk" ? "primary" : "outline-primary"}
                    onClick={() => setMapType("risk")}
                  >
                    Risk Level
                  </Button>
                </ButtonGroup>
              </div>

              {settlements && (
                <Form.Select
                  size="sm"
                  value={selectedSettlement?.id || ""}
                  onChange={(e) => {
                    const settlement = settlements.find(
                      (s) => s.id === e.target.value
                    );
                    if (settlement) zoomToSettlement(settlement);
                  }}
                >
                  <option value="">Select Settlement</option>
                  {settlements.map((settlement) => (
                    <option key={settlement.id} value={settlement.id}>
                      {settlement.name}
                    </option>
                  ))}
                </Form.Select>
              )}
            </Card.Body>
          </Card>
        </div>
      )}

      {/* Legend */}
      <div
        className="position-absolute bottom-0 end-0 m-3"
        style={{ zIndex: 1000 }}
      >
        <Card>
          <Card.Body className="p-2">
            <div className="small">
              <strong>
                {mapType === "heat" ? "Temperature" : "Risk Level"}
              </strong>
              <div className="mt-1">
                {mapType === "heat" ? (
                  <>
                    <div className="d-flex align-items-center mb-1">
                      <div
                        style={{
                          width: "15px",
                          height: "10px",
                          backgroundColor: "blue",
                          marginRight: "5px",
                        }}
                      ></div>
                      <span>Cool (&lt;30°C)</span>
                    </div>
                    <div className="d-flex align-items-center mb-1">
                      <div
                        style={{
                          width: "15px",
                          height: "10px",
                          backgroundColor: "yellow",
                          marginRight: "5px",
                        }}
                      ></div>
                      <span>Warm (30-35°C)</span>
                    </div>
                    <div className="d-flex align-items-center">
                      <div
                        style={{
                          width: "15px",
                          height: "10px",
                          backgroundColor: "red",
                          marginRight: "5px",
                        }}
                      ></div>
                      <span>Hot (&gt;35°C)</span>
                    </div>
                  </>
                ) : (
                  <>
                    <div className="d-flex align-items-center mb-1">
                      <div
                        style={{
                          width: "15px",
                          height: "10px",
                          backgroundColor: "green",
                          marginRight: "5px",
                        }}
                      ></div>
                      <span>Normal</span>
                    </div>
                    <div className="d-flex align-items-center mb-1">
                      <div
                        style={{
                          width: "15px",
                          height: "10px",
                          backgroundColor: "orange",
                          marginRight: "5px",
                        }}
                      ></div>
                      <span>Caution</span>
                    </div>
                    <div className="d-flex align-items-center">
                      <div
                        style={{
                          width: "15px",
                          height: "10px",
                          backgroundColor: "darkred",
                          marginRight: "5px",
                        }}
                      ></div>
                      <span>Danger</span>
                    </div>
                  </>
                )}
              </div>
            </div>
          </Card.Body>
        </Card>
      </div>

      <div ref={mapRef} style={{ height: "100%", width: "100%" }} />
    </div>
  );
};

export default HeatMap;
