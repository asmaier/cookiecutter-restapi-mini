from fastapi.testclient import TestClient

from {{ cookiecutter.project_package_name }} import __name__ as pkg_name
from {{ cookiecutter.project_package_name }} import __version__ as pkg_version
from {{ cookiecutter.project_package_name }}.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"name": pkg_name, "version": pkg_version}


def test_hello():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}
