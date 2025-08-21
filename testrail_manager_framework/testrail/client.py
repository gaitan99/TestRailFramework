from http import HTTPStatus
from typing import Optional, Final
import logging
import requests

from testrail_manager_framework.utils.exceptions import TestRailAPIError
from testrail_manager_framework.utils.logger_config import setup_logging
from testrail_manager_framework.utils.scenario import Scenario
from testrail_manager_framework.config import get_username, get_password
import json

logger = logging.getLogger(__name__)
setup_logging()

TIMEOUT_S: Final[int] = 10

TESTRAIL_URL = 'https://spacego.testrail.io/'
ADD_CASE_ENDPOINT = 'index.php?/api/v2/add_case/'
GET_SECTIONS_ENDPOINT = 'index.php?/api/v2/get_sections/'
GET_CASES_ENDPOINT = 'index.php?/api/v2/get_cases/'
UPDATE_CASE_ENDPOINT = 'index.php?/api/v2/update_case/'
GET_CASE_ENDPOINT = 'index.php?/api/v2/get_case/'
ADD_SECTION = 'index.php?/api/v2/add_section/'
UPDATE_SECTION = 'index.php?/api/v2/update_section/'


def concatenate_background_steps(steps):
    background = ""
    for step in steps:
        background += f"{step['keyword']} {step['text']} \n"
    return background


def update_tc_on_testrail(test_case, test_case_id):
    url = f"{TESTRAIL_URL}{UPDATE_CASE_ENDPOINT}{test_case_id}"
    logger.info("Updating test case on TestRail: title=%s, id=%s", test_case.get("title"), test_case_id)

    try:
        response = requests.post(
            url,
            headers={'Content-Type': 'application/json'},
            auth=(get_username(), get_password()),
            json=test_case,
            timeout=TIMEOUT_S,
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logger.error("HTTP error while updating test case on TestRail: title=%s, id=%s  %s", test_case.get("title"),
                     test_case_id, e)
        raise TestRailAPIError(
            message="Failed to update test case on TestRail",
            status_code=getattr(e.response, "status_code", None),
            response_text=getattr(e.response, "text", str(e))
        )

    data = response.json()
    return str(data["id"])


def upload_tc_to_testrail(test_case, section_id):
    url = f"{TESTRAIL_URL}{ADD_CASE_ENDPOINT}{section_id}"

    logger.info("Uploading test case to TestRail: title=%s, section_id=%s", test_case.get("title"), section_id)

    try:
        response = requests.post(
            url,
            headers={'Content-Type': 'application/json'},
            auth=(get_username(), get_password()),
            json=test_case,  # Esto maneja serialización y header
            timeout=TIMEOUT_S
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logger.error("HTTP error while uploading test case on TestRail: title=%s, %s", test_case.get("title"), e)
        raise TestRailAPIError(
            message="Failed to upload test case to TestRail",
            status_code=getattr(e.response, "status_code", None),
            response_text=getattr(e.response, "text", str(e))
        )
    data = response.json()
    return str(data["id"])


def get_testrail_sections(project_id, suite_id=None):
    all_sections = []
    limit = 250
    offset = 0

    while True:
        url = f"{TESTRAIL_URL}{GET_SECTIONS_ENDPOINT}{project_id}&limit={limit}&offset={offset}"
        if suite_id:
            url += f"&suite_id={suite_id}"

        logger.info("Fetching sections from TestRail: %s", url)

        try:
            response = requests.get(
                url,
                headers={'Content-Type': 'application/json'},
                auth=(get_username(), get_password()),
                timeout=TIMEOUT_S,
            )
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            logger.error("HTTP error while getting sections from TestRail: %s , %s", url, e)
            raise TestRailAPIError(
                message=f"Failed to fetch TestRail sections",
                status_code=getattr(e.response, "status_code", None),
                response_text=getattr(e.response, "text", str(e))
            )

        data = response.json()

        sections = data.get("sections", [])
        all_sections.extend(sections)

        if len(sections) < limit:
            break

        offset += limit

    return {
        (sec.get("parent_id"), sec["name"]): sec["id"]
        for sec in all_sections
    }


def get_all_testrail_cases(project_id, suite_id=None):
    all_cases = []
    limit = 250
    offset = 0

    while True:
        url = f"{TESTRAIL_URL}{GET_CASES_ENDPOINT}{project_id}&limit={limit}&offset={offset}"
        if suite_id:
            url += f"&suite_id={suite_id}"

        logger.info("Fetching all cases from TestRail: %s", url)

        response = requests.get(
            url,
            headers={'Content-Type': 'application/json'},
            auth=(get_username(), get_password()),
            timeout=TIMEOUT_S
        )

        if response.status_code == HTTPStatus.OK:
            data = response.json()
            cases = data.get('cases', [])
            all_cases.extend(cases)
        else:
            logger.error(
                "Failed to fetch cases for project_id %i (status %s): %s",
                project_id, response.status_code, response.text
            )
            raise TestRailAPIError(
                message="Failed to fetch cases from TestRail",
                status_code=response.status_code,
                response_text=response.text
            )

        if len(cases) < limit:
            break

        offset += limit

    return all_cases


def get_automation_testrail_cases(project_id, suite_id=None):
    all_cases = []
    limit = 250
    offset = 0

    while True:
        url = f"{TESTRAIL_URL}{GET_CASES_ENDPOINT}{project_id}&limit={limit}&offset={offset}"
        if suite_id:
            url += f"&suite_id={suite_id}"

        logger.info("Fetching cases: %s", url)

        response = requests.get(
            url,
            headers={'Content-Type': 'application/json'},
            auth=(get_username(), get_password()),
            timeout=10
        )

        if response.status_code == HTTPStatus.OK:
            data = response.json()
            cases = data.get('cases', [])
            automation_cases = [
                case for case in cases
                if case.get("custom_automation") is True
            ]
            all_cases.extend(automation_cases)
        else:
            logger.error(
                "Error while getting TCs with Automation Filter from TestRail's project with ID: (%i) "
                "(status %s): %s", project_id, response.status_code, response.text
            )
            raise TestRailAPIError(
                message="Failed to get automation cases from TestRail",
                status_code=response.status_code,
                response_text=response.text
            )

        if len(cases) < limit:
            break

        offset += limit

    return all_cases


def get_testrail_case(case_id):
    response = requests.get(
        TESTRAIL_URL + GET_CASE_ENDPOINT + f'{case_id}',
        headers={'Content-Type': 'application/json'},
        auth=(get_username(), get_password()),
    ).json()

    if response.status_code == HTTPStatus.OK:
        return response
    else:
        logger.error("Error while getting TC with ID : (%s) (status %s): %s", case_id, response.status_code,
                     response.text)
        raise TestRailAPIError(
            message="Failed to get case",
            status_code=response.status_code,
            response_text=response.text
        )


def detect_x_sentence(x, line):
    return line.startswith("x")


def format_tc_for_testrail(scenario, section_id, background_steps):
    scenario = Scenario(scenario['name'], section_id, scenario.get('steps', []), background_steps)
    return scenario


def add_id_tag_to_scenario(scenario, new_id):
    if 'tags' not in scenario:
        scenario['tags'] = []

    scenario['tags'] = [
        tag for tag in scenario['tags']
        if not tag.get('name', '').startswith('@ID_')
    ]
    scenario['tags'].insert(0, {
        'name': f'@ID_{new_id}',
        'location': {
            'line': 1,
            'column': 1
        }
    })

    return scenario


def get_scenario_id_from_tags(tags) -> Optional[int]:
    if tags:
        for tag in tags:
            if tag['name'].startswith("@ID_"):
                return int(tag['name'].split("_")[1])
    return None


def add_section(username: str, password: str, project_id: int, directory_name: str,
                parent_id: Optional[int] = None) -> dict:
    url = f"{TESTRAIL_URL}/index.php?/api/v2/add_section/{project_id}"
    data = {
        "name": directory_name,
        "parent_id": parent_id,
    }

    response = requests.post(
        url,
        auth=(username, password),
        json=data
    )

    if response.status_code == HTTPStatus.OK:
        return response.json()
    else:
        logger.error("Error while section with name: (%s) (status %s): %s", directory_name, response.status_code,
                     response.text)
        raise TestRailAPIError(
            message="Failed to create section",
            status_code=response.status_code,
            response_text=response.text
        )


def read_feature_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def create_section_on_testrail(directory_name, project_id, parent_id: Optional[int] = None):
    return add_section(get_username(), get_password(), project_id, directory_name, parent_id)


def update_section_description_on_testrail(section_id, section_description_path):
    if section_id:
        data = read_feature_file(section_description_path)
        update_section_description(get_username(), get_password(), section_id, data)


def update_section_description(username: str, password: str, section_id: int, description: str):
    url = f"{TESTRAIL_URL}{UPDATE_SECTION}{section_id}"
    data = {
        "description": description,
    }

    response = requests.post(
        url,
        auth=(username, password),
        json=data
    )

    if response.status_code == HTTPStatus.OK:
        return response.json()

    else:
        logger.error("Error updating section with ID: (%s) (status %s): %s", section_id, response.status_code,
                     response.text)
        raise TestRailAPIError(
            message="Failed to update description section",
            status_code=response.status_code,
            response_text=response.text
        )
