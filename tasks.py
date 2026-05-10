import os
from invoke import task

@task
def run(c):
    env = {"PYTHONPATH": "."}
    c.run("python src/main.py", env=env)

@task
def build(c):
    c.run(
        "pyinstaller --noconfirm --onedir --windowed "
        "--add-data \"data/config.json;data/.\" "
        "--add-data \"data/questions.json;data/.\" "
        "--name Lab3 "
        "--paths . "
        "src/main.py"
    )
 