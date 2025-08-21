import typer
from testrail_manager_framework.commands import project_configs
from testrail_manager_framework.manager import create_automation_test_case_manager, update_repository_to_testrail
from testrail_manager_framework.feature.feature_reader import FeatureReader

app = typer.Typer()


def process_project(name, path, folder_number):
    typer.echo(f"▶ Processing project: {name} with pathing : {path}, and number : {folder_number}", err=False)
    feature_reader = FeatureReader(path, folder_number)
    test_case_manager = create_automation_test_case_manager(path, folder_number)
    update_repository_to_testrail(feature_reader, test_case_manager)
    typer.echo("Finished processing project", err=False)


@app.command()
def run(project: str = None):
    if project is None:
        for name, config in project_configs.items():
            process_project(name, config['path'], config['folder_number'])
    elif project in project_configs:
        config = project_configs[project]
        process_project(project, config['path'], config['folder_number'])
    else:
        typer.echo("⚠ Project not found.", err=True)


if __name__ == "__main__":
    app()
