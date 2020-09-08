import React, { Component } from "react";

import {
  BackgroundImage,
  BackgroundContent,
  Box,
  NavStyle  
} from "../stylesheets/image.css";

class Background extends Component {
  state = {};
  render() {
    return (
      <React.Fragment>
        <div className="container-fluid BackgroundImage">
          <div className="BackgroundContent">
            <div className="text-center Box">
              <p>this is paragraph</p>
              <button className="btn btn-primary btn-sm m-2">show more</button>
            </div>
          </div>
        </div>
        <nav className="nav nav-justified NavStyle">
          <a className="nav-item nav-link" href="#">
            Active
          </a>
          <a className="nav-item nav-link" href="#">
            Link
          </a>
          <a className="nav-item nav-link" href="#">
            Link
          </a>
          <a className="nav-item nav-link " href="#">
            Disabled
          </a>
        </nav>
      </React.Fragment>
    );
  }
}

export default Background;
