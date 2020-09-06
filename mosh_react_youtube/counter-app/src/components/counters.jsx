import React, { Component } from "react";
import Counter from "./counter";

class Counters extends Component {
  state = {
    counters: [
      { id: 1, value: 0 },
      { id: 2, value: 0 },
      { id: 3, value: 2 },
      { id: 4, value: 0 },
    ],
  };
  constructor() {
    super();
    this.handleDelete = this.handleDelete.bind(this);
  }

  handleDelete(counterId) {
    console.log("Event handler delte called", counterId);
    const counters = this.state.counters.filter((c) => c.id !== counterId);
    this.setState({ counters });
  }

  handleIncrement = (counter) => {
    console.log("handle increment", counter);
    const counters = [...this.state.counters];
    counters.map((c) =>
      c.id === counter.id ? (c.value = c.value + 1) : (c.value = c.value)
    );
    this.setState({ counters });
  };

  handleReset = () => {
    console.log("handle reset called");
    const counters = this.state.counters.map((c) => {
      c.value = 0;
      return c;
    });
    this.setState({ counters });
  };

  handleDecrement = (counter) => {
    console.log("handle decrement", counter);
    const counters = [...this.state.counters];
    counters.map((c) =>
      c.id === counter.id
        ? (c.value = c.value <= 0 ? (c.value = 0) : c.value - 1)
        : (c.value = c.value)
    );
    this.setState({ counters });
  };

  handleTotal = () => {
    let count = 0;
    const counters = this.state.counters;
    counters.map((c) => {
      count += c.value;
    });

    return count;
  };

  totalItem = () => {
    let count = 0;
    const counters = [...this.state.counters];
    counters.map((c) => {
      c.value > 0 ? (count += 1) : (count += 0);
    });
    return count;
  };


  render() {
    return (
      <div>
        <h3>{this.totalItem()}</h3>
        <button
          onClick={() => this.handleReset()}
          className="btn btn-warning btn-sm m-2"
        >
          Reset
        </button>
        {this.state.counters.map((counter) => (
          <Counter
            key={counter.id}
            onDelete={this.handleDelete}
            onReset={this.handleReset}
            onIncrement={this.handleIncrement}
            onDecrement={this.handleDecrement}
            counter={counter}
          ></Counter>
        ))}
        <h3>Total: {this.handleTotal()}</h3>
      </div>
    );
  }
}

export default Counters;
