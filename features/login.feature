Feature: Login Functionality

  Background:
    Given I launch the browser and open SauceDemo

  @smoke
  Scenario Outline: Successful login with standard user
    When I login using username "<username>" and "<password>"
    Then I should be redirected to the inventory page
    And the page header should display "Products"

    Examples:
      | username        | password      |
      | standard_user   | secret_sauce  |

   Scenario Outline: Invalid Login Attempts
    When I login using username "<username>" and "<password>"
    Then I should see error message "<error_message>"

    Examples:
      | username        | password       | error_message                                                                 |
      | standard_user   | wrong_pass     | Epic sadface: Username and password do not match any user in this service     |
      | locked_out_user | secret_sauce   | Epic sadface: Sorry, this user has been locked out.                           |
#      |                 | secret_sauce   | Epic sadface: Username is required                                             |
#      | standard_user   |                | Epic sadface: Password is required