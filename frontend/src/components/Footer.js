import React from "react";
import { Container, Row, Col } from "react-bootstrap";

const Footer = () => {
  return (
    <footer className="footer bg-dark text-white mt-5">
      <Container>
        <Row>
          <Col className="text-center">
            <p className="mb-2">
              <strong>Manila Heat Index Analyzer</strong> - NASA Space Hackathon
              2025
            </p>
            <p className="mb-0 small">
              Powered by NASA MODIS satellite data • Built with React & Python
            </p>
          </Col>
        </Row>
      </Container>
    </footer>
  );
};

export default Footer;
