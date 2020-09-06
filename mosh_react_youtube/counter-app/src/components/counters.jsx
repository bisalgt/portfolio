import React, { Component } from "react";
import Counter from "./counter";

class Counters extends Component {
  render() {
    return (
      <div>
        <h3>{this.props.onTotalType()}</h3>
        <button
          onClick={() => this.props.onReset()}
          className="btn btn-warning btn-sm m-2"
        >
          Reset
        </button>
        {this.props.counters.map((counter) => (
          <Counter
            key={counter.id}
            onDelete={this.props.onDelete}
            onReset={this.props.onReset}
            onIncrement={this.props.onIncrement}
            onDecrement={this.props.onDecrement}
            counter={counter}
          ></Counter>
        ))}
        <h3>Total: {this.props.onTotalItem()}</h3>
      </div>
    );
  }
}

export default Counters;
