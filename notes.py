import os
from pathlib import Path
import click
import crud

"""To be able to use our cli commands, we need a way to bring it to the entrypoint
We turn our entrypoint into a click group...
a group is a command that nest other commands otherwise known as sub commands

CONTEXT

once we have the context of our directory, we can use it in our other commands to actually save the files for example
"""


@click.group()
@click.version_option()
@click.pass_context  # for creating context...pass_context is a property and not a method
def cli(ctx: click.Context) -> None:
    # print("I am fricking available!!!...Let's GOOOO!!!!")
    """A simple note taking application"""

    """this just use or create the example_notes folder if it does not exist"""
    notes_directory = os.path.expanduser("example_notes")

    if not os.path.exists(notes_directory):
        os.mkdir(notes_directory)

    """ENDS here"""

    # store the directory for notes as part of the context...this way, click is able to remember the directory
    ctx.obj = {"notes_directory": Path(notes_directory)}


cli.add_command(crud.create)
cli.add_command(crud.read)
