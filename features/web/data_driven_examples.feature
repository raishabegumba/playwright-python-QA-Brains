@datadriven @examples
Feature: Data-Driven Testing Examples

  Background:
    Given user is logged into ecommerce application

  @datadriven
  Scenario Outline: Add products to cart with different quantities
    When user adds products with indexes "<product_indexes>"
    Then cart badge should display "<expected_count>"

    Examples: Product addition scenarios
      | product_indexes | expected_count |
      | 0               | 1              |
      | 0,1,2           | 3              |
      | 1,3,5,7         | 4              |

  @datadriven
  Scenario Outline: Cart quantity operations
    Given user adds products with indexes "<initial_products>"
    And user opens cart page
    When user "<action>" quantity by "<amount>"
    Then cart badge should display "<final_count>"

    Examples: Quantity manipulation scenarios
      | initial_products | action   | amount | final_count |
      | 0,1,2            | increase | 2      | 5           |
      | 0,1,2            | decrease | 1      | 2           |
      | 0,1              | increase | 3      | 5           |

  @datadriven
  Scenario Outline: Checkout with different user details
    Given user adds products with indexes 0,2
    And user opens cart page
    And user proceeds to checkout
    When user enters first name "<first_name>" last name "<last_name>" zip "<zip_code>"
    And user continues checkout
    And user finishes the order
    Then order confirmation page should be displayed

    Examples: User details scenarios
      | first_name | last_name | zip_code |
      | John       | Doe       | 400052   |
      | Jane       | Smith     | 400001   |
      | Robert     | Johnson   | 400050   |
