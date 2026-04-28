@regression @login
Feature: User Login Functionality

  Background:
    Given I navigate to the login page

  @smoke @datadriven
  Scenario Outline: Successful login and logout with valid credentials
    When I enter email "<email>"
    And I enter password "<password>"
    And I click the Login button
    Then I should be logged in successfully
    When I click the user menu button
    And I click the Log out button
    And I click the Logout confirmation button
    Then I should be logged out

    Examples: Valid user credentials
      | email                   | password    |
      | test@qabrains.com       | Password123 |
      | practice@qabrains.com   | Password123 |
      | student@qabrains.com    | Password123 |

  @regression @datadriven
  Scenario Outline: Login validation with invalid credentials
    When I enter email "<email>"
    And I enter password "<password>"
    And I click the Login button
    Then I should see error message "<expected_error>"

    Examples: Invalid login scenarios
      | email                   | password    | expected_error                    |
      |                         |             | Email is a required field         |
      |                         |             | Password is a required field      |
      | test@qabrains.com       | 123456      | Password is incorrect.            |
      | test@qabrains.com1      | Password123 | Username is incorrect.            |
