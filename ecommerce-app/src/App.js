import React, { Component } from "react";
import logo from "./logo.svg";
import "./App.css";

import NavBar from "./components/navbar";
import Item from "./components/item";
import Background from "./components/backgroundimg";
import { render } from "@testing-library/react";

import Form from "./components/forms";

import Footer from "./components/footer";

class App extends Component {
  state = {
    items: [
      { id: 1, value: 1 },
      { id: 2, value: 1 },
      { id: 3, value: 1 },
      { id: 4, value: 1 },
    ],
    cartItems: [],
    showCartItems: { value: false },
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
    if (cartItems.length === 0) {
      cartItems.push(item);
    }
    for (let i = 0; i < cartItems.length; i++) {
      if (cartItems[i] === item) {
        break;
      }
      if (i === cartItems.length - 1) {
        cartItems.push(item);
      }
    }
    this.setState({ cartItems });
    console.log(cartItems);
  };
  LengthCart = () => {
    console.log(this.state.cartItems);
  };
  showCart = () => {
    const showCartItems = this.state.showCartItems;
    showCartItems.value = true;
    this.setState({ showCartItems });
  };
  showAllItems = () => {
    const showCartItems = this.state.showCartItems;
    showCartItems.value = false;
    this.setState({ showCartItems });
  };
  MainBody = () => {
    return (
      <Item
        items={this.state.items}
        onIncrement={this.handleIncrement}
        onDecrement={this.handleDecrement}
        onAddToCart={this.AddToCart}
      />
    );
  };

  render() {
    console.log(this.state.showCartItems);
    if (!this.state.showCartItems.value) {
      return (
        <React.Fragment>
          <NavBar
            Length={this.state.cartItems.length}
            onShowCartItems={this.showCart}
          />
          <Background />
          {this.MainBody()}
          <Form />
          <Footer />
        </React.Fragment>
      );
    } else {
      return (
        <React.Fragment>
          <NavBar
            Length={this.state.cartItems.length}
            onShowCartItems={this.showCart}
          />
          <Background />
          <h1>
            {" "}
            cart itemss{" "}
            <button
              onClick={() => {
                this.showAllItems();
              }}
              className="btn btn-primary btn-sm m-2 p-2"
            >
              show home
            </button>
          </h1>
          <ul>
            {this.state.cartItems.map((item) => (
              <li>
                {item.id} ---- {item.value}{" "}
              </li>
            ))}
          </ul>
          <Footer />
        </React.Fragment>
      );
    }
  }
}

export default App;
