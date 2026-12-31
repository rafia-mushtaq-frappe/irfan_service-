from setuptools import find_packages, setup

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

# get version from __version__ variable in irfan_service/__init__.py
from irfan_service import __version__ as version

setup(
    name="irfan_service",
    version=version,
    description="Irfan Service - Professional Amendment Letter / Service Certificate requests for former employees",
    author="Yaseer Digital Services Platform",
    author_email="it@example.com",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
)