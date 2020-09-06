import React, { Component } from "react";

class Counter extends Component {
  constructor(props) {
    super(props);
    // this.state = {
    //   value: this.props.counter.value,
    // };
  }

  render() {
    console.log(this.props);
    return (
      <div>
        <h4>{this.props.id}</h4>
        <span className={this.badgeClass()}>{this.formatCount()}</span>
        <button
          onClick={() => {
            this.props.onIncrement(this.props.counter);
          }}
          className="btn btn-secondary btn-sm"
        >
          Increment
        </button>

        <button
          onClick={() => {
            this.props.onDecrement(this.props.counter)   ;
          }}
          className="btn btn-secondary btn-sm"
        >
          Decrement
        </button>

        <button
          onClick={() => this.props.onDelete(this.props.counter.id)}
          className="btn btn-danger btn-sm m-2"
        >
          Delete
        </button>
      </div>
    );
  }
  formatCount() {
    let value = this.props.counter.value;
    return value === 0 ? "Zero" : value;
  }
  badgeClass() {
    let value = this.props.counter.value;
    let classes = "badge m-2 badge-";
    classes += value === 0 ? "warning" : "primary";
    return classes;
  }
}

export default Counter;
