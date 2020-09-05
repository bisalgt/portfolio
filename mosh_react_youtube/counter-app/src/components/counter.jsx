import React, { Component } from "react";

class Counter extends Component {
  constructor(props) {
    super(props);
    this.state = {
      value: this.props.value,
    };
  }

  handleIncrement = (product) => {
    this.setState({ value: this.state.value + 1 });
  };

  render() {
    console.log(this.props);
    return (
      <div>
        <span className={this.badgeClass()}>{this.formatCount()}</span>
        <button
          onClick={() => {
            this.handleIncrement(this.state.tags);
          }}
          className="btn btn-secondary btn-sm"
        >
          Increment
        </button>
      </div>
    );
  }
  formatCount() {
    let value = this.state.value;
    return value === 0 ? "Zero" : value;
  }
  badgeClass() {
    let value = this.state.value;
    let classes = "badge m-2 badge-";
    classes += value === 0 ? "warning" : "primary";
    return classes;
  }
}

export default Counter;
