Feature: Jenkins pipeline orchestration and Slack notifications

  @ID_67826
  Scenario: Pipeline triggers on merge to master
    Given A Merge Request was approved and merged into master
    When CI pipeline runs on Jenkins
    Then Sync script is executed with all projects parameters
    And It finishes correctly

  @ID_67827
  Scenario: Pipeline triggers on merge to master by CI pipeline merge to master and no script is executed
    Given CI Pipeline merges changes from scripts to master
    Then CI Pipeline is triggered again
    And No scripts is executed
    And It finishes correctly

  @ID_67828
  Scenario: No-op sync when nothing changed
    Given Repository and TestRail are already aligned
    When Sync script runs
    Then No sections or cases are created or updated
    And It finishes correctly

  @ID_67829
  Scenario: Slack notification on init
    Given Sync started
    When Jenkins posts to Slack channel
    Then Message contains building link and build information

  @ID_67830
  Scenario: Slack notification on success
    Given Sync finished successfully
    When Jenkins posts to Slack channel
    Then Message contains build link and build information
    And It's marked on green correctly

  @ID_67831
  Scenario: Slack notification on failure with error summary
    Given Sync failed due to an API error
    When Jenkins posts to Slack channel
    Then Message contains build link and main error message
    And It's marked on red correctly
