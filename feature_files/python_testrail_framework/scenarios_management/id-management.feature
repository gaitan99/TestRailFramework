Feature: Test case ID management between repository and TestRail

  @ID_67839
  Scenario: Create new case when scenario has no ID
    Given Scenario has no ID assigned on it's feature file
    When Scripts manages the scenario
    Then Test case is uploaded correctly to TestRail on the same path that has in the repository
    And The new TestRail ID is written into the feature file
    And It's response is 200

  @ID_67840
  Scenario: Update existing case when scenario has ID
    Given Scenario has ID assigned on it's feature file
    When Scripts manages the scenario
    Then Test case is updated correctly to TestRail test case with the same ID
    And It's response is 200
