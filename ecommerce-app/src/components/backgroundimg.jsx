import React, { Component } from "react";

import {
  BackgroundImage,
  BackgroundContent,
  Box,
  NavStyle,
} from "../stylesheets/image.css";

class Background extends Component {
  state = {};
  render() {
    return (
      <React.Fragment>
        <div className="container-fluid BackgroundImage">
          <div className="BackgroundContent">
            <div className="text-center Box">
              <p>
                This is a wider card with supporting text below as a natural
                lead.
              </p>
              <button className="btn btn-secondary btn-sm m-2">show more</button>
            </div>
          </div>
        </div>
        <nav className="nav nav-justified NavStyle">
          <a className="nav-item nav-link" href="#">
            Accesories
          </a>
          <a className="nav-item nav-link" href="#">
            Handsets
          </a>
          <a className="nav-item nav-link" href="#">
            Consumables
          </a>
          <a className="nav-item nav-link " href="#">
            Medicines
          </a>
        </nav>
      </React.Fragment>
    );
  }
}

export default Background;
