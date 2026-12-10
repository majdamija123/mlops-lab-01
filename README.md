

\# MLOps Lab 01 - Customer Churn Prediction



\## Project Overview after modification in lab4



This project demonstrates an end-to-end MLOps lifecycle

for a customer churn prediction system.



It covers data generation, preprocessing, model training,

evaluation, model registration, API deployment,

drift monitoring, retraining and rollback.



\## Project Structure



```text

mlops-lab-01/

├── data/

├── models/

├── registry/

├── logs/

├── reports/

├── src/

│   ├── generate\_data.py

│   ├── prepare\_data.py

│   ├── pipeline\_utils.py

│   ├── train.py

│   ├── evaluate.py

│   ├── register.py

│   ├── api.py

│   ├── monitor\_drift.py

│   └── rollback.py

├── .gitignore

└── README.md

```



\## Technologies



\- Python

\- Pandas

\- NumPy

\- Scikit-learn

\- FastAPI

\- Uvicorn

\- Joblib



\## MLOps Workflow



1\. Environment setup

2\. Data generation

3\. Data preprocessing

4\. Model training

5\. Model evaluation

6\. Model registration

7\. API deployment

8\. Data drift monitoring

9\. Model retraining

10\. Model rollback



\## Installation



Create a virtual environment:



```bash

python -m venv venv\_mlops

```



Activate it on Windows:



```powershell

.\\venv\_mlops\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

pip install pandas numpy scikit-learn fastapi uvicorn joblib

```



\## Execution



Generate the dataset:



```bash

python src/generate\_data.py

```



Prepare data:



```bash

python src/prepare\_data.py

```



Train the model:



```bash

python src/train.py

```



Evaluate the model:



```bash

python src/evaluate.py

```



Register the model:



```bash

python src/register.py --gate-f1 0.70

```



Start the API:



```bash

uvicorn src.api:app --reload

```



Monitor drift:



```bash

python src/monitor\_drift.py

```



Retrain:



```bash

python src/train.py --version v2

```



Rollback:



```bash

python src/rollback.py

```



\## Evaluation Results



\- Validation F1-score: 0.7216

\- Test F1-score: 0.7081

\- Baseline F1-score: 0.6957

\- Registration threshold: 0.70



\## Objective



The objective is to demonstrate how Machine Learning

models can be trained, deployed, monitored and managed

throughout their lifecycle using MLOps practices.



