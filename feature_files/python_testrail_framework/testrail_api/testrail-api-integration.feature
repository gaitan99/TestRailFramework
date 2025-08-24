Feature: TestRail API integration basics

  @ID_24
  Scenario: Get sections and cases pagination is handled
    Given Project has more than 250 sections or cases
    When Client fetches sections and cases
    Then Client iterates over pages using limit and offset until completion
    And It's response is 200

  @ID_25
  Scenario: Create section returns 200
    When User creates a section on TestRail
    Then It's response is 200
    And Section is created correctly with the same pathing that has in the repository

  @ID_26
  Scenario: Update case returns 200
    Given A case exists on TestRail
    When Client updates the case fields
    Then It's response is 200

  @ID_27
  Scenario: Get section from TestRail returns 200
    When Client call TestRail endpoint for section
    Then It's response is 200
    And Section is returned correctly

  @ID_28
  Scenario: Get case from TestRail returns 200
    When Client call TestRail endpoint for case
    Then It's response is 200
    And Case is returned correctly

  @ID_29
  Scenario: Get sections from TestRail returns 200
    When Client call TestRail endpoint for sections
    Then It's response is 200
    And Sections are returned correctly

  @ID_30
  Scenario: Get case from TestRail returns 200
    When Client call TestRail endpoint for cases
    Then It's response is 200
    And Cases are returned correctly
