from pathlib import Path

TESTRAIL_URL = 'https://spacego.testrail.io/'
API_ENDPOINT = 'index.php?/api/v2/add_case/'

ROOT_DIR = Path(__file__).parent.parent.parent.resolve()

core_folder_path = ROOT_DIR / "feature_files" / "core"
mundoslots_folder_path = ROOT_DIR / "feature_files" / "mundoslots"
slotfactory_folder_path = ROOT_DIR / "feature_files" / "slotfactory"
slotcom_folder_path = ROOT_DIR / "feature_files" / "slotcom"
locobingo_folder_path = ROOT_DIR / "feature_files" / "locobingo"
python_framework_folder_path = ROOT_DIR / "feature_files" / "python_testrail_framework"

core_folder_number = 6
slotfactory_folder_number = 5
slotcom_folder_number = 1
locobingo_folder_number = 10
mundoslots_folder_number = 8
python_framework_folder_number = 14

project_configs = {
    'core': {'path': core_folder_path, 'folder_number': core_folder_number},
    'locobingo': {'path': locobingo_folder_path, 'folder_number': locobingo_folder_number},
    'mundoslots': {'path': mundoslots_folder_path, 'folder_number': mundoslots_folder_number},
    'python_testrail_framework': {'path': python_framework_folder_path,
                                  'folder_number': python_framework_folder_number},
    'slotcom': {'path': slotcom_folder_path, 'folder_number': slotcom_folder_number},
    'slotfactory': {'path': slotfactory_folder_path, 'folder_number': slotfactory_folder_number},
}
