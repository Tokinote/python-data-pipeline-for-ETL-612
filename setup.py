from setuptools import setup, find_packages

setup(
    name="etl-612-pipeline",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.0.0",
        "requests>=2.31.0"
    ],
    extras_require={
        "dev": ["pytest>=7.4.0", "black>=23.7.0", "flake8>=6.1.0"]
    },
    description="A medium python data pipeline for ETL project",
    author="ETL-612 Developer",
    python_requires=">=3.9",
)
