import logging
from testrail_manager_framework.feature.local_file_dataclasses import SECTION_DESCRIPTION_FILENAME, FEATURE_EXTENSION, \
    is_description_file, is_feature_file, set_correct_path_name
from testrail_manager_framework.testrail.client import get_testrail_sections, get_all_testrail_cases, \
    create_section_on_testrail, get_automation_testrail_cases, update_section_description_on_testrail
from pathlib import Path
from testrail_manager_framework.utils.logger_config import setup_logging


class TestCaseManager:

    def __init__(self, folder_path, project_id, automation=None):
        self._logger = logging.getLogger(__name__)
        setup_logging()
        self._automation = automation
        self._project_id = project_id
        self._folder_path = folder_path
        self._testrail_sections = get_testrail_sections(project_id)
        if self._automation:
            self._testrail_cases = get_automation_testrail_cases(project_id)
        else:
            self._testrail_cases = get_all_testrail_cases(project_id)

    @property
    def automation(self):

        return self._automation

    @property
    def project_id(self):

        return self._project_id

    @property
    def folder_path(self):

        return self._folder_path

    @property
    def testrail_cases(self):

        return self._testrail_cases

    @property
    def testrail_sections(self):

        return self._testrail_sections

    def set_testrail_sections_index(self, key, value):

        self._testrail_sections[key] = value

    def find_testrail_cases_by_name(self, scenario_name):

        for case in self.testrail_cases:
            if case['title'] == scenario_name:
                self._logger.info("--Found TC on Testrail with name: '%s' and ID: '%s", scenario_name, case['id'])
                return case
        return None

    def find_testrail_case_by_id(self, id):
        for case in self.testrail_cases:
            if case['id'] == id:
                return case
        return None

    def find_testrail_pathing_id(self, path_list):
        parent_id = None
        for path_name in path_list:
            path_name = set_correct_path_name(path_name)
            key = (parent_id, path_name)
            section_id = self.testrail_sections.get(key)
            if section_id is None:
                self._logger.info(">> Create section on testrail with name: '%s'", path_name)
                new_section = create_section_on_testrail(path_name, self.project_id, parent_id)
                section_id = new_section["id"]
                self.set_testrail_sections_index(key, section_id)
            parent_id = section_id

        return parent_id

    def update_section_descriptions(self, path_list, path):
        parent_id = None
        for path_name in path_list:
            if parent_id and is_description_file(path_name):
                update_section_description_on_testrail(parent_id, Path(path))
                return
            else:
                path_name = set_correct_path_name(path_name)
                key = (parent_id, path_name)
                parent_id = self.testrail_sections.get(key)
        return

