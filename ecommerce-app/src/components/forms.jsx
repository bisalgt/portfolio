import React, { Component } from "react";

import { FormBlock, FormField, FormSide } from "../stylesheets/image.css";

class Form extends Component {
  state = {};
  render() {
    return (
      <div className="row FormBlock m-4 p-2">
        <div className="col-md-4 FormField">
          <form>
            <div className="form">
              <div className="form-group">
                <label htmlFor="inputEmail4">Email</label>
                <input type="email" className="form-control" id="inputEmail4" />
              </div>
              <div className="form-group">
                <label htmlFor="inputPassword4">Password</label>
                <input
                  type="password"
                  className="form-control"
                  id="inputPassword4"
                />
              </div>
            </div>
            <div className="text-center">
              {" "}
              <button className="btn btn-success btn-lg m-2 p-2">Submit</button>
            </div>
          </form>
        </div>
        <div className="col-md-8 FormSide">
          This is a wider card with supporting text below as a natural lead-in
          to additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.This is a
          wider card with supporting text below as a natural lead-in to
          additional content. This content is a little bit longer.
        </div>
      </div>
    );
  }
}

export default Form;
