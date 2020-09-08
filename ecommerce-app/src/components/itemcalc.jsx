import React, { Component } from "react";

class ItemCalc extends Component {
  state = { data1: { id: 1, value: 1 } };
  render() {
    return (
      <div className="">
        <button
          onClick={() => {
            console.log("clickedd +");
            this.props.onIncrement(this.props.item);
          }}
          className="btn btn-warning btn-sm m-2 pl-3 pr-3 pt-1 pb-1"
        >
          +
        </button>
        <span className="badge badge-primary m-2 p-4">
          {this.props.item.value}
        </span>
        <button onClick={() =>(this.props.onDecrement(this.props.item))}  className="btn btn-warning btn-sm m-2 pl-3 pr-3 pt-1 pb-1">
          -
        </button>
      </div>
    );
  }
}

export default ItemCalc;
