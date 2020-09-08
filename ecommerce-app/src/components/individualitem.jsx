import React, { Component } from "react";

import dragon from "../dragon.jpg";
import { BlockMargin, ImageItem } from "../stylesheets/image.css";

import ItemCalc from "./itemcalc";

class IndividualItem extends Component {
  render() {
    return (
      <div className="col-md-4 BlockMargin text-center">
        <img src={dragon} className="ImageItem rounded" />
        <ItemCalc item={this.props.item} items={this.props.items} 
        onIncrement={this.props.onIncrement}
        onDecrement={this.props.onDecrement} />
        <button onClick={() => this.props.onAddToCart(this.props.item)} className="btn btn-primary btn-sm m-2">Add to cart</button>
      </div>
    );
  }
}

export default IndividualItem;
