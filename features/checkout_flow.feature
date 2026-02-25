Feature: End-to-End Checkout Flow
  As a user, I want to complete a purchase from my cart.

  Background:
    Given I launch the browser and open SauceDemo

  Scenario: Full checkout flow from cart to finish
    When I login using username "standard_user" and "secret_sauce"
    Then I should be redirected to the inventory page
    When I add "Sauce Labs Backpack" to the cart
    And I click the cart icon
    Then I should be on the "Your Cart" page
    When I click "Checkout"
    And I enter shipping info "Akshit" "D" "560066"
    Then I should see the "Checkout: Overview" page
    When I click "Finish"
    Then the success header should read "Thank you for your order!"