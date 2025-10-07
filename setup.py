from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="ANIME-RECOMMENDER-USING-GRAFANA",
    version="0.1",
    author="Vishal Goyal",
    packages=find_packages(),
    install_requires = requirements,
)