import React, { Component } from "react";
import logo from "./logo.svg";
import "./App.css";

import NavBar from "./components/navbar";
import Item from "./components/item";
import Background from "./components/backgroundimg";
import { render } from "@testing-library/react";

class App extends Component {
  state = {
    items: [
      { id: 1, value: 1 },
      { id: 2, value: 1 },
      { id: 3, value: 1 },
      { id: 4, value: 1 },
    ],
    cartItems: [],
  };

  handleIncrement = (product) => {
    console.log("handle increment called", product);
    const items = [...this.state.items];
    items.map((item) => {
      item.id === product.id
        ? (item.value = item.value + 1)
        : (item.value = item.value);
    });
    this.setState({ items });
    console.log("handle increment called", product);
  };

  handleDecrement = (product) => {
    console.log("handle DecrementhandleDecrement called", product);
    const items = [...this.state.items];
    items.map((item) => {
      item.id === product.id
        ? item.value > 0
          ? (item.value = item.value - 1)
          : (item.value = 0)
        : (item.value = item.value);
    });
    this.setState({ items });
    console.log("handle DecrementhandleDecrement called", product);
  };
  AddToCart = (item) => {
    console.log("add to cart", item);
    const cartItems = [...this.state.cartItems];
    cartItems.length > 0 ? (cartItems.map((cartItem) =>
    cartItem !== item
      ? cartItems.push(item)
      : console.log("its already matched")
  )) : console.log('zero length');
    this.setState({ cartItems });
    console.log(cartItems);
  };
  LengthCart = () => {
    console.log(this.state.cartItems);
  };
  render() {
    return (
      <React.Fragment>
        <NavBar Length={this.state.cartItems.length} />
        <button
          onClick={() => {
            this.LengthCart();
          }}
          className="btn btn-success btn-lg m-3 p-3"
        >
          CartITemss
        </button>
        <Background />
        <Item
          items={this.state.items}
          onIncrement={this.handleIncrement}
          onDecrement={this.handleDecrement}
          onAddToCart={this.AddToCart}
        />
      </React.Fragment>
    );
  }
}

export default App;
