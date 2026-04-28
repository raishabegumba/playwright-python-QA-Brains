@regression @checkout
Feature: Checkout functionality

  As a customer with products in cart
  I want to complete checkout
  So that I can place an order successfully

  Background:
    Given user is logged into ecommerce application
    And user adds products with indexes 0,2
    And user opens cart page
    And user proceeds to checkout

  @smoke
  Scenario: Checkout page should load
    Then checkout information page should be displayed

  @smoke
  Scenario: Successful order placement
    When user enters checkout details
    And user continues checkout
    And user finishes the order
    Then order confirmation page should be displayed

  @regression
  Scenario: Continue shopping after successful order
    When user enters checkout details
    And user continues checkout
    And user finishes the order
    And user clicks continue shopping
    Then products page should be displayed

  @regression
  Scenario: Cancel checkout from information page
    When user cancels checkout
    Then cart page labels should be visible

  @regression @negative
  Scenario: Submit checkout with blank fields
    When user continues checkout
    Then checkout overview page should be displayed

  @regression @negative
  Scenario: Submit checkout with missing first name
    When user enters first name "" last name "Begum" zip "400052"
    And user continues checkout
    Then checkout information page should remain displayed

  @regression @negative
  Scenario: Submit checkout with missing zip code
    When user enters first name "Raisha" last name "Begum" zip ""
    And user continues checkout
    Then checkout information page should remain displayed

  @validation
  # Scenario: Checkout overview page validations
  #   When user enters checkout details
  #   And user continues checkout
  #   Then checkout overview page should be displayed
  #   And price summary should be visible