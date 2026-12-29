\# Data Pipeline — Level 1



Reproducible Conda environment and JupyterLab setup for local data pipelines.



\## Prerequisites

\- \[Miniconda](https://www.anaconda.com/docs/getting-started/miniconda/main) and Git installed.



\## Setup

```bash

git clone \[https://github.com/](https://github.com/)<your-username>/data-pipeline-level1.git

cd data-pipeline-level1

conda env create -f environment.yml

conda activate pipeline-env

python -m ipykernel install --user --name pipeline-env --display-name "Python (pipeline-env)"

```



\## Run

\- \*\*Interactive (JupyterLab):\*\*

&#x20; ```bash

&#x20; conda activate pipeline-env

&#x20; jupyter lab

&#x20; ```

&#x20; Open `notebooks/01\_ingest\_check.ipynb` and select the \*\*Python (pipeline-env)\*\* kernel.



\- \*\*Script / CLI:\*\*

&#x20; ```bash

&#x20; conda activate pipeline-env

&#x20; python src/pipeline.py

&#x20; ```

