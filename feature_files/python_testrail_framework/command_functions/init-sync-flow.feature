Feature: One-time init and recurring sync flow with Automation tag

  @ID_67832
  Scenario: Init assigns TestRail IDs to existing cases and tags them as Automation
    Given Repository scenarios already exist on TestRail without IDs in feature files
    When Init script runs for the product
    Then Each matched scenario in repo is assigned its TestRail case ID in the feature file
    And Matching TestRail cases are tagged with "Automation"
    And It's response is 200

  @ID_67833
  Scenario: Sync only processes cases tagged as Automation
    Given Some product cases in TestRail are not tagged "Automation"
    And Others are tagged "Automation"
    When Sync script runs
    Then Only "Automation" tagged cases are fetched
    And Non tagged cases are not modified
    And It's response is 200

  @ID_67834
  Scenario: Init is idempotent
    Given Init script was executed previously for the same product
    When Init script runs again
    Then No duplicate IDs are written
    And No duplicate tags are added
    And It's response is 200

  @ID_67835
  Scenario: Misconfigured project id or path fails with actionable error
    Given Config contains an unknown folder number
    When Sync runs
    Then A clear configuration error is logged
    And Exit code is non-zero
