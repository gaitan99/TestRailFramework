Feature: Path rules and normalization

  @ID_67841
  Scenario: Ignore parent product folder when creating sections
    Given Feature path contains product folder as first level
    When Scripts manages the repository
    Then Parent product folder is not created as a section
    And It's response is 200

  @ID_67842
  Scenario: Normalize names for features
    Given A feature named "reset-password.feature"
    When Subsection is created
    Then TestRail subsection is named "Reset password"
    And It's response is 200

  @ID_67843
  Scenario: Normalize names for sections
    Given A section named "login_configuration"
    When Section is created
    Then TestRail section is named "Login configuration"
    And It's response is 200
