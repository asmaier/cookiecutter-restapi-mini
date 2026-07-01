from fastapi import FastAPI

from {{ cookiecutter.project_slug }} import __name__ as pkg_name
from {{ cookiecutter.project_slug }} import __version__ as pkg_version

app = FastAPI()

@app.get("/")
async def root():
    return {"name": pkg_name, "version": pkg_version}


@app.get("/hello")
async def hello():
    return {"message": "Hello World"}

