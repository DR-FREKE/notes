# Notes CLI (Click)

A small command-line notes app built with Python `click`.

It supports two commands:

- `create`: create a note by name (stores note data under `./example_notes/`)
- `read`: read a note by name (currently displays the note title and tags)

## Requirements

- Python >= 3.13
- `click` (installed via the project)

## Installation

From this directory (`notes/`):

```bash
pip install -e .
```

This installs a `notes` command (entry point defined in `pyproject.toml`).

## Usage

### Create a note

Creates a file named `NAME.md` inside `./example_notes/`.

```bash
notes create NAME --content "your note text" [--tags "tag1,tag2,tag3"]
```

Notes:
- If the note file already exists, the command exits with a non-zero status.
- `--content` is required (it’s prompted if not provided).
- `--tags` is optional and expects a comma-separated list.

### Read a note

```bash
notes read NAME
```

Notes:
- The command looks for `./example_notes/NAME.md`.
- It currently prints:
  - `title: NAME`
  - `tags: [...]`
- The note `content` is stored in the file but is not printed by the current implementation.

## Where notes are stored

When you run the CLI, it uses a directory named `example_notes` relative to your current working directory.

So this will create/read files in:

- `./example_notes/NAME.md`

## Example

```bash
notes create myfirstnote --content "Hello world" --tags "work,youtube"
notes read myfirstnote
```

