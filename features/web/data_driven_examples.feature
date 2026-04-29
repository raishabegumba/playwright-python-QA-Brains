@datadriven @examples
Feature: Data-Driven Login Testing

  @datadriven
  Scenario Outline: Login with different credentials
    Given I navigate to the login page
    When I enter email "<email>"
    And I enter password "<password>"
    And I click the Login button
    Then I should see "<expected_result>"

    Examples: Login credential scenarios
      | email                    | password      | expected_result           |
      | student@qabrains.com    | Password123   | Login successful          |
      | wrong@qabrains.com      | Password123   | Username is incorrect     |
      | student@qabrains.com    | WrongPassword | Password is incorrect     |
      | empty@qabrains.com      | Password123   | Username is incorrect     |
      | student@qabrains.com    |              | Password is incorrect     |
      |                         | Password123   | Email is a required field  |
      | student@qabrains.com    |              | Password is a required field |
      |                         |              | Email is a required field  |

  # Commented out scenarios for future implementation
  # @datadriven
  # Scenario Outline: Add products to cart with different quantities
  #   Background:
  #     Given user is logged into ecommerce application
  #   When user adds products with indexes "<product_indexes>"
  #   Then cart badge should display "<expected_count>"

  #   Examples: Product addition scenarios
  #     | product_indexes | expected_count |
  #     | 0               | 1              |
  #     | 0,1,2           | 3              |
  #     | 1,3,5,7         | 4              |

  # @datadriven
  # Scenario Outline: Cart quantity operations
  #   Background:
  #     Given user is logged into ecommerce application
  #   Given user adds products with indexes "<initial_products>"
  #   And user opens cart page
  #   When user "<action>" quantity by "<amount>"
  #   Then cart badge should display "<final_count>"

  #   Examples: Quantity manipulation scenarios
  #     | initial_products | action   | amount | final_count |
  #     | 0,1,2            | increase | 2      | 5           |
  #     | 0,1,2            | decrease | 1      | 2           |
  #     | 0,1              | increase | 3      | 5           |

  # @datadriven
  # Scenario Outline: Checkout with different user details
  #   Background:
  #     Given user is logged into ecommerce application
  #   Given user adds products with indexes 0,2
  #   And user opens cart page
  #   And user proceeds to checkout
  #   When user enters first name "<first_name>" last name "<last_name>" zip "<zip_code>"
  #   And user continues checkout
  #   And user finishes the order
  #   Then order confirmation page should be displayed

  #   Examples: User details scenarios
  #     | first_name | last_name | zip_code |
  #     | John       | Doe       | 400052   |
  #     | Jane       | Smith     | 400001   |
  #     | Robert     | Johnson   | 400050   |
