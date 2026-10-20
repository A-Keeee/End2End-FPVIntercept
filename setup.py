from setuptools import setup, find_packages

setup(
    name="aerointercept",
    version="0.3.0",
    description="End2End-FPVIntercept: learned-guidance and full-frame UAV interception",
    packages=find_packages(exclude=["tests"]),
    python_requires=">=3.10",
    install_requires=[
        "numpy>=1.21",
        "pyyaml>=5.4",
    ],
)
