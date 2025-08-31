import click

from email.mime import image
from pathlib import Path
from jinja2 import Template

SIM_ENGINE_DIR = Path(__file__).parent.parent.resolve() / "sim_app" / "sim_engine"
EXEC_SIM_ENGINE_TEMPLATE_DIR = SIM_ENGINE_DIR / "exe_sim_engine_template"


def generate_sim_engine(name: str):
    engine_dir: Path = SIM_ENGINE_DIR / f"{name.lower()}_sim_engine"
    for template_file in EXEC_SIM_ENGINE_TEMPLATE_DIR.iterdir():
        if template_file.is_file():
            template: Template = Template(template_file.read_text())
            content = template.render(name=name, image="python:3.11-slim")
            target_file = engine_dir / template_file.relative_to(
                EXEC_SIM_ENGINE_TEMPLATE_DIR
            ).with_suffix(".py")
            target_file.parent.mkdir(parents=True, exist_ok=True)
            target_file.write_text(content + "\n")
            print(f"-- {target_file.relative_to(SIM_ENGINE_DIR)}")


@click.group()
def cli():
    pass


@cli.command()
@click.option("--count", default=1, help="Number of greetings.")
@click.option("--name", prompt="Your name", help="The person to greet.")
def hello(count, name):
    """Simple program that greets NAME for a total of COUNT times."""
    for x in range(count):
        click.echo("Hello %s!" % name)


if __name__ == "__main__":
    cli()
