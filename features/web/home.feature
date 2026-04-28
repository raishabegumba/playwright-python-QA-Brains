@regression @home @cart
Feature: Home page cart functionality

  @smoke @home @cart
  Scenario: Add product to cart from home page
    Given user is logged in as "student@qabrains.com"
    When user adds a product to cart
    Then product should be added successfully
    And cart count should be updated