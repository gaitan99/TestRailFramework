import logging
from typing import Union
from pathlib import Path

from testrail_manager_framework.feature.feature_writer import FeatureWriter
from testrail_manager_framework.testrail.client import concatenate_background_steps, get_scenario_id_from_tags, \
    add_id_tag_to_scenario, update_tc_on_testrail, upload_tc_to_testrail
from testrail_manager_framework.testrail.test_case_manager import TestCaseManager
from testrail_manager_framework.utils.logger_config import setup_logging
from testrail_manager_framework.utils.scenario import Scenario

logger = logging.getLogger(__name__)

def create_automation_test_case_manager(folder_path, project_id):
    return TestCaseManager(folder_path, project_id, not None)


def create_non_automation_test_case_manager(folder_path, project_id):
    return TestCaseManager(folder_path, project_id)


def update_repository_to_testrail(feature_reader, test_case_manager):
    for feature in feature_reader.features:
        manage_scenarios_from_local_features(feature_reader, test_case_manager, feature.directory_path)
    manage_section_descriptions_from_local_sections(feature_reader, test_case_manager)


def manage_section_descriptions_from_local_sections(feature_reader, test_case_manager):
    for directory in feature_reader.directories:
        description_path = directory.description_path
        if description_path:
            test_case_manager.update_section_descriptions(get_relative_path_from_feature_files(description_path),
                                                          description_path)


def get_relative_path_from_feature_files(path: Union[str, Path]) -> list[str]:
    path = Path(path)
    key_folder = "feature_files"

    try:
        parts = path.parts
        idx = parts.index(key_folder)
    except ValueError:
        raise ValueError(f"Scenarios directory not found: '{key_folder}' in '{path}'")

    relative_parts = parts[idx + 2:]
    return list(relative_parts)


def manage_scenarios_from_local_features(feature_reader, test_case_manager, path):
    feature_reader.parse_gherkin_text(path)
    cambios = False

    def create_section():
        return test_case_manager.find_testrail_pathing_id(get_relative_path_from_feature_files(path))

    if feature_reader.background:
        background_steps = concatenate_background_steps(feature_reader.background)
    else:
        background_steps = ""

    scenarios = feature_reader.scenarios
    for i in range(len(scenarios)):
        if test_case_manager.automation:
            cambios = eval_scenario_sync(scenarios[i], background_steps, test_case_manager,
                                         create_section) or cambios
        else:
            cambios = eval_scenario_init(scenarios[i], background_steps, test_case_manager,
                                         create_section) or cambios

    if cambios:
        FeatureWriter(feature_reader.gherkin_document, path)
        logger.info(" File updated: %s", path)
    else:
        logger.info(" No changes applied to the file.")


def eval_scenario_init(scenario, background_steps, testrail_case_manager, create_section):
    id = get_scenario_id_from_tags(scenario.get('tags', []))
    testrail_case = testrail_case_manager.find_testrail_case_by_id(id) \
        if id else testrail_case_manager.find_testrail_cases_by_name(scenario["name"])
    changed = False

    if testrail_case:
        scenario_formatted = Scenario(scenario['name'], testrail_case["section_id"], scenario.get('steps', []),
                                      background_steps, scenario.get('examples', None)).to_testrail_string
        if not id:
            add_id_tag_to_scenario(scenario, testrail_case['id'])
            changed = True
        update_tc_on_testrail(scenario_formatted, testrail_case['id'])

    else:
        logger.info("TC does not exist on TestRail, uploading TC")
        section_id = create_section()
        scenario_formatted = Scenario(scenario['name'], section_id, scenario.get('steps', []), background_steps,
                                      scenario.get('examples', None)).to_testrail_string
        scenario_id = upload_tc_to_testrail(scenario_formatted, section_id)
        add_id_tag_to_scenario(scenario, scenario_id)
        changed = True

    return changed


def eval_scenario_sync(scenario, background_steps, testrail_case_manager, create_section):
    id = get_scenario_id_from_tags(scenario.get('tags', []))
    changed = False

    if id:
        testrail_case = testrail_case_manager.find_testrail_case_by_id(id)
        if testrail_case:
            scenario_formatted = Scenario(
                scenario['name'],
                testrail_case["section_id"],
                scenario.get('steps', []),
                background_steps,
                scenario.get('examples', None)
            ).to_testrail_string

            update_tc_on_testrail(scenario_formatted, testrail_case['id'])
        else:
            section_id = create_section()
            scenario_formatted = Scenario(
                scenario['name'],
                section_id,
                scenario.get('steps', []),
                background_steps,
                scenario.get('examples', None)
            ).to_testrail_string
            scenario_id = upload_tc_to_testrail(scenario_formatted, section_id)
            add_id_tag_to_scenario(scenario, scenario_id)
            changed = True
    else:
        section_id = create_section()
        scenario_formatted = Scenario(
            scenario['name'],
            section_id,
            scenario.get('steps', []),
            background_steps,
            scenario.get('examples', None)
        ).to_testrail_string
        scenario_id = upload_tc_to_testrail(scenario_formatted, section_id)
        add_id_tag_to_scenario(scenario, scenario_id)
        changed = True

    return changed
