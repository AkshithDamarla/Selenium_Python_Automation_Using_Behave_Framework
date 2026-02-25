Feature: Inventory Management
  As a user, I want to sort products and manage my shopping cart.

  Background:
    Given I launch the browser and open SauceDemo

  Scenario: Sort  products and verify cart badge increment
    When I login using username "standard_user" and password "secret_sauce"
    And I sort items by "Price (high to low)"
    And I add the first 2 items to the cart
    Then the cart badge should show "2"

  @smoke
  Scenario: Sort products in desc order and validate the order
    When I login using username "standard_user" and password "secret_sauce"
    And I sort items by "Price (high to low)"
    Then the products should be sorted in desc order


  Scenario: Add Item Dynamically By Product Name
    When I login using username "standard_user" and password "secret_sauce"
    And Add Product dynamically by prod name “Sauce Labs Backpack”
    Then “Sauce Labs Backpack” should be displayed in cart