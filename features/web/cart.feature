@regression @cart
Feature: Shopping cart functionality

  As a logged in customer
  I want to manage products in cart
  So that I can purchase selected items

  Background:
    Given user is logged into ecommerce application

  @smoke
  Scenario: Add single product to cart
    When user adds the first product to cart
    Then cart badge should display "1"

  @regression
  Scenario: Add multiple products to cart
    When user adds products with indexes 0,2,5
    Then cart badge should display "3"

  @regression
  Scenario: Remove product from cart
    Given user adds products with indexes 0,1
    When user removes first product from cart
    Then cart badge should display "1"

  @regression
  Scenario: Increase product quantity
    Given user adds the first product to cart
    And user opens cart page
    When user increases quantity by 2
    Then cart badge should display "3"

  @regression
  Scenario: Decrease product quantity
    Given user adds products with indexes 0,1,2
    And user opens cart page
    When user decreases quantity by 1
    Then cart badge should display "2"

  @regression
  Scenario: Remove last item from cart
    Given user adds the first product to cart
    And user opens cart page
    When user removes first product from cart
    Then cart should be empty or badge hidden

  @regression @boundary
  Scenario: Quantity should not go below minimum
    Given user adds the first product to cart
    And user opens cart page
    When user decreases quantity by 5
    Then quantity should remain valid

  @regression @ui
  Scenario: Cart labels should be visible
    Given user adds the first product to cart
    And user opens cart page
    Then cart page labels should be visible