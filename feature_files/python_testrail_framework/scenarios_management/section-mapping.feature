Feature: Section and subsection mapping from repository to TestRail

  Background:
    Given Feature files are located under the feature_files root
    And Parent product folder must not be created as a section on TestRail

  @ID_67844
  Scenario: Top-level directory becomes a TestRail section only if it contains .feature files
    Given A directory "payments" with a section_description.txt but no .feature files
    When Scripts manages the repository
    Then No section is created on TestRail for "payments"
    And It's response is 200

  @ID_67845
  Scenario: Each .feature creates a subsection under its parent section
    Given A directory "auth" containing "login.feature" and "reset-password.feature"
    When Scripts manages the repository
    Then Section "auth" exists on TestRail
    And Subsection "login" exists under "auth"
    And Subsection "reset-password" exists under "auth"
    And It's response is 200

  @ID_67846
  Scenario: Parent folder is ignored in TestRail hierarchy
    Given Feature path "product_x/command_functions/testrail-api-sync-flow.feature"
    When Scripts manages the repository
    Then No TestRail section is created for "product_x"
    And Subsection "testrail-api-sync-flow" is created under "command_functions"
    And It's response is 200

  @ID_67847
  Scenario: Section description is synced from section_description.txt
    Given Directory "cart" contains section_description.txt with "Shopping cart module"
    When Scripts manages the repository
    Then Section "cart" description equals "Shopping cart module"
    And It's response is 200

  @ID_67848
  Scenario: Section description updates when the file changes
    Given Section "cart" exists with description "Shopping cart module"
    And section_description.txt now contains "Cart module – new description"
    When Scripts manages the repository
    Then Section "cart" description is updated to "Cart module – new description"
    And It's response is 200
