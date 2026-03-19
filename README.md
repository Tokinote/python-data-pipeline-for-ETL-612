# Python Data Pipeline for ETL-612

A medium python data pipeline for ETL project. This project demonstrates Python best practices for building robust, scalable, and maintainable data pipelines.

## Installation

1. Clone the repository to your local machine.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Linux/macOS: `source venv/bin/activate`
   - Windows: `uv venv \Scripts\activate`
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -e .
   ```

## Usage

To run the pipeline with the default parameters, execute the core module directly from the command line:

```bash
python -m etl_pipeline.core --source "data/input.csv" --target "data/output.csv"
```

You can also import the `ETLPipeline` class into your own scripts to run it programmatically.
