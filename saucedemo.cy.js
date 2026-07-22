/**
 * SauceDemo E-commerce Test Suite (Cypress)
 * Target site: https://www.saucedemo.com/
 *
 * Setup:
 *   npm install cypress --save-dev
 *
 * Run:
 *   npx cypress open      (interactive mode)
 *   npx cypress run       (headless / CI mode)
 *
 * Place this file inside: cypress/e2e/saucedemo.cy.js
 */

const BASE_URL = "https://www.saucedemo.com/";
const VALID_USER = "standard_user";
const LOCKED_USER = "locked_out_user";
const PASSWORD = "secret_sauce";

// Reusable login command logic (could also be moved to cypress/support/commands.js)
const login = (username, password) => {
  cy.visit(BASE_URL);
  cy.get("#user-name").type(username);
  cy.get("#password").type(password);
  cy.get("#login-button").click();
};

describe("SauceDemo - Login", () => {
  it("logs in successfully with valid credentials", () => {
    login(VALID_USER, PASSWORD);
    cy.url().should("include", "inventory.html");
    cy.get(".title").should("have.text", "Products");
  });

  it("shows error for invalid password", () => {
    login(VALID_USER, "wrong_password");
    cy.get("[data-test='error']")
      .should("be.visible")
      .and("contain.text", "Username and password do not match");
  });

  it("blocks locked out user with correct error message", () => {
    login(LOCKED_USER, PASSWORD);
    cy.get("[data-test='error']")
      .should("be.visible")
      .and("contain.text", "locked out");
  });

  it("shows error when submitting empty credentials", () => {
    cy.visit(BASE_URL);
    cy.get("#login-button").click();
    cy.get("[data-test='error']")
      .should("be.visible")
      .and("contain.text", "Username is required");
  });
});

describe("SauceDemo - Cart & Checkout", () => {
  beforeEach(() => {
    login(VALID_USER, PASSWORD);
    cy.url().should("include", "inventory.html");
  });

  it("adds a single item to the cart", () => {
    cy.get("#add-to-cart-sauce-labs-backpack").click();
    cy.get(".shopping_cart_badge").should("have.text", "1");
  });

  it("adds multiple items and verifies cart count", () => {
    cy.get("button.btn_inventory").each(($btn, index) => {
      if (index < 3) cy.wrap($btn).click();
    });
    cy.get(".shopping_cart_badge").should("have.text", "3");
  });

  it("completes the full checkout flow end-to-end", () => {
    cy.get("#add-to-cart-sauce-labs-backpack").click();
    cy.get(".shopping_cart_link").click();
    cy.url().should("include", "cart.html");

    cy.get("#checkout").click();
    cy.url().should("include", "checkout-step-one.html");

    cy.get("#first-name").type("Muhammad");
    cy.get("#last-name").type("Aish");
    cy.get("#postal-code").type("44000");
    cy.get("#continue").click();

    cy.url().should("include", "checkout-step-two.html");
    cy.get("#finish").click();

    cy.get(".complete-header").should("have.text", "Thank you for your order!");
  });

  it("removes an item from the cart", () => {
    cy.get("#add-to-cart-sauce-labs-backpack").click();
    cy.get("#remove-sauce-labs-backpack").click();
    cy.get(".shopping_cart_badge").should("not.exist");
  });
});
