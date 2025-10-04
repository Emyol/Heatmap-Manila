import React from "react";
import { Navbar, Nav, Container } from "react-bootstrap";
import { LinkContainer } from "react-router-bootstrap";
import {
  FaThermometerHalf,
  FaMap,
  FaBuilding,
  FaChartBar,
  FaBrain,
  FaInfo,
} from "react-icons/fa";

const Navigation = () => {
  return (
    <Navbar bg="dark" variant="dark" expand="lg" className="mb-0">
      <Container fluid>
        <LinkContainer to="/">
          <Navbar.Brand>
            <FaThermometerHalf className="me-2" />
            Manila Heat Index Analyzer
          </Navbar.Brand>
        </LinkContainer>

        <Navbar.Toggle aria-controls="basic-navbar-nav" />
        <Navbar.Collapse id="basic-navbar-nav">
          <Nav className="me-auto">
            <LinkContainer to="/">
              <Nav.Link>
                <FaChartBar className="me-1" />
                Dashboard
              </Nav.Link>
            </LinkContainer>

            <LinkContainer to="/map">
              <Nav.Link>
                <FaMap className="me-1" />
                Heat Map
              </Nav.Link>
            </LinkContainer>

            <LinkContainer to="/settlements">
              <Nav.Link>
                <FaBuilding className="me-1" />
                Settlements
              </Nav.Link>
            </LinkContainer>

            <LinkContainer to="/analytics">
              <Nav.Link>
                <FaChartBar className="me-1" />
                Analytics
              </Nav.Link>
            </LinkContainer>

            <LinkContainer to="/predictions">
              <Nav.Link>
                <FaBrain className="me-1" />
                ML Predictions
              </Nav.Link>
            </LinkContainer>

            <LinkContainer to="/about">
              <Nav.Link>
                <FaInfo className="me-1" />
                About
              </Nav.Link>
            </LinkContainer>
          </Nav>

          <Nav>
            <Nav.Link
              href="https://worldview.earthdata.nasa.gov/"
              target="_blank"
              rel="noopener noreferrer"
            >
              NASA Worldview
            </Nav.Link>
          </Nav>
        </Navbar.Collapse>
      </Container>
    </Navbar>
  );
};

export default Navigation;
