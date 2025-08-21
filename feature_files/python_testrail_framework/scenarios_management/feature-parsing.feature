Feature: Parsing Gherkin into TestRail test cases

  @ID_67836
  Scenario: Background becomes preconditions
    Given A feature with Background steps
    When Scripts manages the scenario
    Then Background is placed into test case preconditions
    And It's response is 200

  @ID_67837
  Scenario: Steps are mapped into description and expected result
    Given A scenario with Given/When/Then steps
    When Scripts manages the scenario
    Then Steps are placed into steps section correctly divided into the description and the result
    And It's response is 200

  @ID_67838
  Scenario Outline: Scenario Outline generates multiple cases from Examples
    Given A Scenario Outline with <rows> example rows
    When Scripts manages the scenario outline
    Then <rows> test cases are created or updated in TestRail
    And It's response is 200

    Examples: 
      | rows |
      | 1 |
      | 2 |
      | 5 |
