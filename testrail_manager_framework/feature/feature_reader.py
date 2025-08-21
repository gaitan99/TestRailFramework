import os
import logging
from typing import Tuple, List, Dict, Optional
from gherkin import Parser
from gherkin.token_scanner import TokenScanner
from testrail_manager_framework.feature.local_file_dataclasses import Directory, Feature, FEATURE_EXTENSION, \
    SECTION_DESCRIPTION_FILENAME


class FeatureReader:

    def __init__(self, folder_path, project_id):
        self._logger = logging.getLogger(__name__)
        self.gherkin_document = None
        self._scenarios = None
        self._background = None
        self._tags = None
        self._feature = None
        self._gherkin_document = None
        self._features, self._directories = self.get_local_files(folder_path, project_id)

    def parse_gherkin_text(self, path):
        gherkin_text = self.read_feature_file(path)
        scanner = TokenScanner(gherkin_text)
        self._gherkin_document = Parser().parse(scanner)
        self._feature = self.gherkin_document.get("feature")
        self._tags = []
        self._background = None
        self._scenarios = []
        if gherkin_text:
            self.parse_document()

    def get_local_files(self, directory: str, section_number: int) -> Tuple[List[Feature], List[Directory]]:
        directories: List[Directory] = []
        features: List[Feature] = []

        try:
            items = os.listdir(directory)
        except Exception as e:
            self._logger.error("Error while accessing %s: %s", directory, e)
            return [], []

        current_directory_entry = Directory(
            directory_name=os.path.basename(directory),
            directory_path=directory
        )

        for item in items:
            item_path = os.path.join(directory, item)

            if os.path.isdir(item_path):
                directories.append(Directory(directory_name=item, directory_path=item_path))
                sub_features, sub_dirs = self.get_local_files(item_path, section_number)
                directories.extend(sub_dirs)
                features.extend(sub_features)

            elif os.path.isfile(item_path):
                lower_name = item.lower().strip()
                if lower_name.endswith(FEATURE_EXTENSION):
                    features.append(Feature(directory_name=item, directory_path=item_path))
                elif lower_name == SECTION_DESCRIPTION_FILENAME:
                    current_directory_entry.description_path = item_path

        directories.append(current_directory_entry)
        return features, directories

    def read_feature_file(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()

    def parse_document(self):
        for child in self._feature['children']:
            if 'background' in child:
                self._background = child['background']['steps']

            if 'scenario' in child:
                scenario = child['scenario']
                self._scenarios.append(scenario)

    @property
    def features(self):
        return self._features

    @property
    def directories(self):
        return self._directories

    @property
    def scenarios(self):
        return self._scenarios

    @property
    def background(self):
        return self._background

    @property
    def tags(self):
        return self._tags

    @property
    def gherkin_document(self):
        return self._gherkin_document

    @gherkin_document.setter
    def gherkin_document(self, value):
        self._gherkin_document = value
