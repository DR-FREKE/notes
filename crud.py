from datetime import datetime
import os
import click
import json


@click.command()
@click.argument(
    "name"
)  # add an argument to the create command...notes create MyFirstFile where my MyFirstFile is the name of the note you want to create
# @click.option(
#     "--version", type=int, default=1
# )  # this adds an option to the command i.e notes create filename --version 3.5
@click.option(
    "--content", type=str, prompt=True, help="Content of the Note"
)  # another option that allows us add the content of the note
@click.option("--tags", help="Comma separated list of tags")
@click.pass_context
def create(
    ctx: click.Context,
    name: str,
    content: str,
    tags: str,
) -> None:
    "Create a new note"
    # notes_directory = os.path.expanduser(
    #     "~/.example_notes"
    # )  # OR dynamically create the directory whenever the create command is run...the below code
    # notes_directory = os.path.join(os.getcwd(), "example_notes")
    """A better option than creating the folder in the create command will be to create the folder dynamically
     in the notes.py where the group command runs
     
     Once a context is provided i.e the directory for our folder, we can use that to save the file"""
    notes_directory = ctx.obj["notes_directory"]
    note_name = f"{name}.md"
    note_path = os.path.join(notes_directory, note_name)

    if os.path.exists(note_path):
        """notice we use click.echo instead of print...we could have use print or even a logger but
        what click.echo give use is that we're able to show messages in the same way
        (that is it works exactly the same) in different terminal environment like bash, sh or even windows console
        """
        click.echo(f"note with title {name} already exists")
        exit(1)

    note_data = {
        "content": content,
        "tags": tags.split(",") if tags else [],
        "created_at": datetime.now().isoformat(),
    }

    with open(note_path, "a+") as file:
        json.dump(note_data, file)
    click.secho(f"Note {name} has been created!")


"""command to read a note that was created"""


@click.command()
@click.argument("name")
@click.pass_context
def read(ctx: click.Context, name: str) -> None:
    """Read a note by name passed as argument"""

    # get notes_directory from context i.e the location where the note store or placed
    notes_directory = ctx.obj["notes_directory"]
    note_name = f"{name}.md"  # the actual note...gotten by name

    # get full path
    note_path = os.path.join(notes_directory, note_name)

    if not os.path.exists(note_path):
        click.echo(f"this file with name {name} does not exists")
        exit(1)

    with open(note_path, "r") as file:
        note_data = json.load(file)

    click.echo(f"title: {name}")
    click.echo(f"tags: {note_data['tags']}")
