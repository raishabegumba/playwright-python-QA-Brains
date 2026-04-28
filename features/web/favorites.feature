@regression @favorites
Feature: Favorites / Wishlist functionality

  As a logged in user
  I want to manage favorite products
  So that I can quickly revisit preferred items

  Background:
    Given user is logged into ecommerce application

  @smoke
  Scenario: Add product to favorites
    When user adds first product to favorites
    Then product should be added to favorites

  @regression
  Scenario: Remove product from favorites
    Given user adds first product to favorites
    When user removes first product from favorites
    Then product should be removed from favorites

  @regression
  Scenario: Open favorites page
    Given user adds first product to favorites
    When user opens favorites page
    Then favorites page should be displayed

  @regression
  Scenario: Product should appear in favorites list
    Given user adds first product to favorites
    When user opens favorites page
    Then favorite product "Sample Shirt Name" should be visible

  @regression
  Scenario: Open product details from favorites
    Given user adds first product to favorites
    And user opens favorites page
    When user opens favorite product "Sample Shirt Name"
    Then product details page for "Sample Shirt Name" should be displayed

  @regression
  Scenario: Add multiple favorites
    When user adds favorite products 0,1,2
    And user opens favorites page
    Then multiple favorites should be visible

  @regression
  Scenario: Remove all favorites
    Given user adds favorite products 0,1
    And user opens favorites page
    When user removes all favorites
    Then favorites page should be displayed