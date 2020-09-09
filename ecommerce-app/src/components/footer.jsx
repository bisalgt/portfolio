import React, { Component } from "react";

import FooterClass from "../stylesheets/image.css";

class Footer extends Component {
  render() {
    return (
      <div className="FooterClass">
        <div className="row">
          <div className="col-sm">
            This is a wider card with supporting text below as a natural lead-in
            to additional content. This content is a little bit longer.
          </div>
          <div className="col-sm">
            This is a wider card with supporting text below as a natural lead-in
            to additional content. This content is a little bit longer.
          </div>
          <div className="col-sm">
            This is a wider card with supporting text below as a natural lead-in
            to additional content. This content is a little bit longer.
          </div>
        </div>
        <hr />
        <p>
          @2020. This is a wider card with supporting text below as a natural
          lead-in to additional content. This content is a little bit longer.{" "}
        </p>
      </div>
    );
  }
}

export default Footer;
