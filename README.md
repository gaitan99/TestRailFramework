# TestRailFramework

![banner](docs/SpaceGoLogo.png)

---

## Index

- [Requirements](#requirements)
  - [Install IntelliJ PyCharm Community](#-install-intellij-pycharm-community)
  - [Cloning the Repository](#-cloning-the-repository)
  - [Install Python](#-install-python)
- [Setup](#setup)
  - [Select Python Interpreter](#-select-python-interpreter)
  - [Create Virtual Environment (venv)](#-create-virtual-environment-venv)
  - [Activate Virtual Environment and Install Requirements](#-activate-virtual-environment-and-install-requirements)
  - [Setting TestRail API Variables](#-setting-testrail-api-variables)
- [Use of the Repository](#-use-of-the-repository)
  - [Test Folder and Feature Naming Convention](#-test-folder-and-feature-naming-convention)
  - [Writing Scenarios in Gherkin](#-writing-scenarios-in-gherkin)
  - [Feature Declaration](#-feature-declaration)
  - [Best Practices](#best-practices)
- [Workflow for Synchronizing Repository with TestRail](#-workflow-for-synchronizing-repository-with-testrail)
- [Project Commands](#-project-commands)

---

The objective of this framework is to facilitate the use and creation of BDD-type cases within TestRail.

---

## Requirements

It is strongly recommended to use **PyCharm** because of its compatibility and ease of use with Python.

### Install IntelliJ PyCharm Community

#### From JetBrains Toolbox

- Open **JetBrains Toolbox**
- Install **PyCharm Community Edition**

#### From JetBrains Website

- Go to the [JetBrains Community Edition download page](https://www.jetbrains.com/pycharm/download/)
- Download and install it

---

### Cloning the Repository

To get started, clone this repository and navigate into the project folder:

1. Go to **Git > Clone > Repository Url**
2. Introduce framework url
   ```bash
   https://github.com/gaitan99/TestRailFramework.git
   ```
3. Introduce your desired **location for repository**
4. Click on **Clone**

---

### Install Python

1. Use **Python 3.10** or higher
2. Download from [python.org](https://www.python.org/downloads/)
3. Install it

---

## Setup

### Select Python Interpreter

In PyCharm:

1. Go to **File > Settings > Project: TestRailFramework > Python Interpreter**
2. Click **Add Interpreter**
3. Choose **Virtualenv Environment** → select the Python 3.10+ version you installed
4. Apply and save changes

### Create Virtual Environment (venv)

PyCharm can create it automatically when adding the interpreter.  
Alternatively, from the terminal inside PyCharm:

```bash
python -m venv venv
```

### Activate Virtual Environment and Install Requirements

First, activate the virtual environment created in the previous step.

- **Windows**:

```bash
venv\Scripts\activate
```

- **Linux / Mac:**

```bash
source venv/bin/activate
```

Once the virtual environment is active, install the project requirements:

```bash
pip install -r requirements.txt
```

---

### Setting TestRail API Variables

**_Important:_** Your TestRail user must have **admin permissions** to access TestRail endpoints.  
If you do not have admin permissions, you must request them from your TestRail administrator.

1. **Generate an API Key in TestRail**

   - Log in to **TestRail**
   - Click your user profile in the top-right corner of the UI
   - Go to **My Settings**
   - Open the **API Keys** tab
   - Click **Add Key**, provide a name for the key, and generate it
   - **Make sure to save the API key you are given**

   ![banner](docs/create_apikey.png)

2. **Create a `.env` file** in the root of the project with the following variables:

   ```env
   TESTRAIL_USER=<your_testrail_email>
   TESTRAIL_PASS=<the_api_key_you_generated>
   ```

---

## Use of the Repository

### Test Folder and Feature Naming Convention

To keep the test structure consistent:

- **Folders** must use `snake_case` → lowercase words separated by underscores `_`
- **Feature files** must use `kebab-case` → lowercase words separated by hyphens `-`

```bash
project_root/
│
├── features_files/
│   ├── project_name/
│   │   ├── action_flow/
│   │   │   └── action-flow-commands.feature
│   │   ├── user_registration/
│   │   │   └── user-registration-validations.feature
│   │   └── password_recovery/
│   │       └── password-recovery.feature
```

The folder structure of the repository is directly mapped into **TestRail**.  
Each folder and feature file corresponds to sections and test cases inside a TestRail project.

```bash
TestRail
└─ Project Name
   ├─ Action Flow
   │  └─ Action flow commands
   │     ├─ [TC] <Scenario 1 from action-flow-commands.feature>
   │     ├─ [TC] <Scenario 2 from action-flow-commands.feature>
   │     └─ [TC] <...>
   ├─ User Registration
   │  └─ User registration validations
   │     ├─ [TC] <Scenario 1 from user-registration-validations.feature>
   │     ├─ [TC] <Scenario 2 from user-registration-validations.feature>
   │     └─ [TC] <...>
   └─ Password Recovery
      └─ Password-Recovery
         ├─ [TC] <Scenario 1 from password-recovery.feature>
         ├─ [TC] <Scenario 2 from password-recovery.feature>
         └─ [TC] <...>
```

**_That's why it's important to make sure you use the same naming convention on both sites so that everything is stored where it belongs._**

---

### Writing Scenarios in Gherkin

This framework uses **Gherkin syntax** to define test cases.  
Each `.feature` file must contain **one single `Feature` declaration** and can include a `Background` section and one or more `Scenarios`.

---

### Feature Declaration

- Each `.feature` file must begin with a single `Feature:` statement.
- It describes the functionality being tested in natural language.

**Example:**

```gherkin
Feature: Jenkins pipeline orchestration and Slack notifications

  Scenario: Pipeline triggers on merge to master
    Given A Merge Request was approved and merged into master
    When CI pipeline runs on Jenkins
    Then Sync script is executed with all projects parameters
    And It finishes correctly
```

#### Background

A Background is used to define steps that are common to all scenarios in the feature file.  
It must start with `Given` and can be extended with `And`.

**Example:**

```gherkin
Background:
  Given the user is on the login page
  And the login form is visible
```

#### Scenario (Normal)

A Scenario describes a specific example of system behavior.  
Steps must follow the **Given / When / Then** structure.  
Additional steps can use **And** or **But**.

**Example:**

```gherkin
Scenario: Successful login with valid credentials
  Given the user enters a valid username and password
  When the user clicks the login button
  Then the user is redirected to the dashboard
```

#### Scenario Outline (Parameterized)

A Scenario Outline is used to run the same scenario with multiple sets of data.  
The placeholders are defined using `< >` and the values are provided in the `Examples` table.

**Example:**

```gherkin
Scenario Outline: Login attempts with different credentials
  Given the user is on the login page
  When the user enters <username> and <password>
  And clicks the login button
  Then the login should <outcome>

Examples:
  | username | password   | outcome   |
  | user1    | pass123    | success   |
  | user2    | wrongpass  | failure   |
```

---

### Best Practices

**_VERY IMPORTANT: After finishing editing a feature file, always format the code to avoid problems when executing the script._**

- Only **one `Feature` per file**.
- Use a **`Background`** when multiple scenarios share the same initial conditions.
- Keep scenarios **short, focused, and written in business-readable language**.
- Use **`Scenario Outline`** when the same flow must be tested with different data inputs.
- Avoid technical details in steps — keep them **high-level and descriptive**.

---

## Workflow for Synchronizing Repository with TestRail

To ensure proper synchronization between the repository and TestRail, follow the workflow below:

1. **Open a Merge Request (MR)**

   - Create a branch with your changes (new scenarios or updates to existing features).
   - Push your branch to the remote repository.
   - Open a **Merge Request** targeting the `master` branch.

2. **Validation of Scenarios/Changes**

   - All changes must be reviewed and validated by peers.
   - Ensure that all `.feature` files follow the agreed conventions:
     - One `Feature` per file
     - Proper use of `Background`, `Scenario`, and `Scenario Outline`
     - Formatted code (no syntax errors)

3. **Merge into Master**

   - Once validations are complete, merge the branch into `master`.
   - The synchronization script will be triggered automatically.

4. **Automatic Script Execution**

   - After merging into `master`, the synchronization script will run.
   - This script updates TestRail with the latest feature files and scenarios.

5. **Verification in TestRail**
   - Log in to **TestRail**.
   - Verify that all features and scenarios are updated correctly.
   - Confirm that new test cases appear and existing ones are updated as expected.

---

## Project Commands

At the user level, it is not necessary to run any commands  
as the pipeline does this automatically when merging changes.  
However, all commands are available to be run.  
In the upper right corner, you can select and run the one you need.

![img.png](docs/img.png)

The framework provides two synchronization modes with TestRail: **`init`** and **`sync`**.  
Each one has a specific purpose and should be used in the correct context.

---

### 🔹 Init

- The `init` mode looks for all **Test Cases (TC)** that **do not have an ID** assigned in the `.feature` files.
- For each TC without an ID, it searches in **all existing Test Cases in TestRail** by **name**.
- If a match is found by name, the TC in the `.feature` file is linked with the existing one in TestRail (the ID is added).
- If there is no match, then a new TC is created and linked to the repository in the correct location.

✅ **Use case**:  
Run `init` when importing an **existing project** into the framework for the first time, to align feature files with already existing TestRail cases.

---

### 🔹 Sync

- The `sync` mode looks for Test Cases by **ID** in TestRail.
- If the ID exists, it updates the corresponding Test Case with the latest steps from the `.feature` file.
- If the ID does not exist (or the TC does not have one yet), it will **create a new Test Case** in the correct section of TestRail.

⚠️ This is the mode that runs automatically in the **CI/CD pipeline** and is the one that should be used in most cases.

✅ **Use case**:  
Run `sync` as part of your daily workflow to keep TestRail updated with new or modified scenarios.
