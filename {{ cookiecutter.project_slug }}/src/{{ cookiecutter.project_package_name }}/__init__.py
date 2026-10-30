# It is defacto standard to offer a variable __version__ in the __init__.py file.
# see https://stackoverflow.com/questions/458550/standard-way-to-embed-version-into-python-package
from importlib.metadata import version

# This will read the version from pyproject.toml
__version__ = version(__name__)
