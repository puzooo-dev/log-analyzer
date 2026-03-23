from setuptools import setup, find_packages

setup(
    name="log-analyzer",
    version="0.1.0",
    packages=find_packages(),  # будет найден пакет src
    python_requires=">=3.9",
    install_requires=[
        "pydantic>=2.0.0",
        "typer>=0.9.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "log-analyzer=src.cli:app",
        ],
    },
)