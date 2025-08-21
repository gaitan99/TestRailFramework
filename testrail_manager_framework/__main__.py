import typer
from testrail_manager_framework.commands import sync_tool, initialize_tool

app = typer.Typer(help="Tool to manage Gherkin Files and TestRail")

app.add_typer(sync_tool.app, name="sync_tool")
app.add_typer(initialize_tool.app, name="initialize_tool")

if __name__ == "__main__":
    app()
