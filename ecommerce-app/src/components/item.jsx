import React, { Component } from "react";
import dragon from "../dragon.jpg";

import IndividualItem from "./individualitem";

import { ImageItem, BlockMargin, Block } from "../stylesheets/image.css";

class Item extends Component {
  state = {};
  // renderElements = () => {
  //   const items = this.props.items;
  //   items.map((item) => {
  //     <IndividualItem
  //       item={item}
  //       items={this.props.items}
  //       onIncrement={this.props.onIncrement}
  //     />;
  //   });
  // };
  render() {
    return (
      <div className="row Block">
        {this.props.items.map((item) => (
          <IndividualItem
            key={item.id}
            item={item}
            items={this.props.items}
            onIncrement={this.props.onIncrement}
            onDecrement={this.props.onDecrement}
            onAddToCart={this.props.onAddToCart}
          />
        ))}
      </div>
    );
  }
}

export default Item;
