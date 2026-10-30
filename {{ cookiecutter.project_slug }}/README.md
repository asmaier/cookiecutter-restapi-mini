# {{ cookiecutter.project_name }}

{{ cookiecutter.project_description }}

## Setup project

    $ uv sync

## Start example app

    $ uv run fastapi dev src/{{ cookiecutter.project_package_name }}/main.py

## Run linter, formatter and tests

    $ uv run ruff check
    $ uv run ruff format --check
    $ uv run pytest -s

## Teardown project

    $ rm -r .venv uv.lock
