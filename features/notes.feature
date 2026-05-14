Feature: Notes API

  As a user
  I want to manage my notes
  So that I can keep track of information

  Scenario: Successfully create a note
    Given I have a valid note payload
    When I send a POST request to "/notes"
    Then the response status code should be 200
    And the response should contain the correct title

  Scenario: Create a note with invalid data
    Given I have an invalid note payload
    When I send a POST request to "/notes"
    Then the response status code should be 422

  Scenario: Get all notes when empty
    Given the database is empty
    When I send a GET request to "/notes"
    Then the response status code should be 200
    And the response should be an empty list

  Scenario: Get all notes when notes exist
    Given I have created a note with title "Test" and content "Body"
    When I send a GET request to "/notes"
    Then the response status code should be 200
    And the response should contain at least one note

  Scenario: Get note by valid ID
    Given I have created a note
    When I send a GET request to "/notes/{id}"
    Then the response status code should be 200
    And the response title should be the title of the created note

  Scenario: Get note by invalid ID
    Given the database is empty
    When I send a GET request to "/notes/999"
    Then the response status code should be 404
    And the response should contain "detail"

  Scenario: Update note by valid ID
    Given I have created a note
    When I send a PUT request to "/notes/{id}" with updated data
    Then the response status code should be 200
    And the response should contain the updated title

  Scenario: Update note by invalid ID
    Given the database is empty
    When I send a PUT request to "/notes/999" with updated data
    Then the response status code should be 404
    And the response should contain "detail"

  Scenario: Delete note by valid ID
    Given I have created a note
    When I send a DELETE request to "/notes/{id}"
    Then the response status code should be 200

  Scenario: Delete note by invalid ID
    Given the database is empty
    When I send a DELETE request to "/notes/999"
    Then the response status code should be 404
    And the response should contain "detail"