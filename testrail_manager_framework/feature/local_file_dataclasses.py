from dataclasses import dataclass, field
from typing import Optional

FEATURE_EXTENSION = ".feature"
SECTION_DESCRIPTION_FILENAME = "section_description.txt"


@dataclass
class Directory:
    directory_name: str
    directory_path: str
    description_path: Optional[str] = None


@dataclass
class Feature:
    directory_name: str
    directory_path: str


def is_feature_file(file):
    return file.endswith(FEATURE_EXTENSION)


def is_description_file(file):
    return file == SECTION_DESCRIPTION_FILENAME


def set_correct_path_name(path_name):
    if is_feature_file(path_name):
        path_name = path_name[:-8]
        path_name = path_name.replace("-", " ")
    else:
        path_name = path_name.replace("_", " ")
    path_name = path_name[0].upper() + path_name[1:]
    return path_name
