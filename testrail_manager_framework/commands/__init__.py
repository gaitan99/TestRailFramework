from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent.parent.resolve()

python_framework_folder_path = ROOT_DIR / "feature_files" / "python_testrail_framework"

python_framework_folder_number = 1

project_configs = {
    'python_testrail_framework': {'path': python_framework_folder_path,'folder_number': python_framework_folder_number},
}
