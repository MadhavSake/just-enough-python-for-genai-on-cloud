# Just Enough Python for GenAI on Cloud

Learn **just enough Python** to build and deploy **Generative AI apps on AWS and GCP** — starting from zero.

## Who this is for
- Complete beginners: **no coding experience needed**, Python can be your first language
- Anyone who wants practical Python for GenAI and the cloud, without heavy theory or math

## How to use this repo
- Every lesson has its own folder: `lesson-NN-topic\`
- Each lesson folder has:
  - `README.md` — explanation, real-world cloud & GenAI examples, common mistakes, and exercises (🟢 Easy · 🟡 Medium · 🔴 Hard)
  - one `.py` file per topic
  - `solutions/` — solutions to the exercises (try first!)
  - `interview-questions.md` — interview questions with hidden answers for self-testing
- Every explanation is available in **English** and **Hindi** (`README.hi.md`, `interview-questions.hi.md`)
- Code is written and tested for **Windows** (also works on Mac/Linux with `python3`)
- New here? Start with **[Lesson 01](lesson-01-install-python/)** — it shows how to install Python on Windows

```powershell
git clone https://github.com/MadhavSake/just-enough-python-for-genai-on-cloud.git
cd just-enough-python-for-genai-on-cloud
python lesson-01-install-python\hello.py
```

From Lesson 11 on, some lessons need extra libraries. Set up a virtual environment once (explained in [Lesson 13](lesson-13-modules-pip-venv/)):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Roadmap

| Phase | Lessons | Topics |
|---|---|---|
| 0 · Start | 01 | Install Python on Windows, your first program |
| 1 · Python Basics | 02–09 | Variables & types, strings, lists & tuples, if/else, loops, dictionaries & sets, functions, **Project #1** |
| 2 · Real-world Python | 10–16 | Files, JSON/YAML, errors, modules & packages, calling web APIs, classes, **Project #2** |
| 3 · Python on the Cloud | 17–20 | AWS with boto3, Google Cloud Python SDK, **Project #3** |
| 4 · GenAI on Cloud | 21–30 | pandas, Amazon Bedrock, Vertex AI, prompts, embeddings, RAG, FastAPI, deployment, AI agents |

## Lessons

| # | Lesson | Code |
|---|---|---|
| 01 | Install Python on Windows & Write Your First Program | [lesson-01-install-python](lesson-01-install-python/) |
| 02 | Variables, Data Types & f-strings | [lesson-02-variables-datatypes](lesson-02-variables-datatypes/) |
| 03 | Strings: Working with Text | [lesson-03-strings](lesson-03-strings/) |
| 04 | Lists & Tuples: Storing Many Values | [lesson-04-lists-tuples](lesson-04-lists-tuples/) |
| 05 | if / else: Making Decisions | [lesson-05-if-else](lesson-05-if-else/) |
| 06 | Loops: Repeating Work | [lesson-06-loops](lesson-06-loops/) |
| 07 | Dictionaries & Sets: Data with Labels | [lesson-07-dicts-sets](lesson-07-dicts-sets/) |
| 08 | Functions: Writing Reusable Code | [lesson-08-functions](lesson-08-functions/) |
| 09 | 🛠️ Project #1: Cloud Cost Estimator CLI | [lesson-09-project-cost-estimator](lesson-09-project-cost-estimator/) |
| 10 | Working with Files | [lesson-10-files](lesson-10-files/) |
| 11 | JSON & YAML: The Language of Cloud and AI | [lesson-11-json-yaml](lesson-11-json-yaml/) |
| 12 | Error Handling: Scripts That Don't Crash | [lesson-12-error-handling](lesson-12-error-handling/) |
| 13 | Modules, `pip` and Virtual Environments | [lesson-13-modules-pip-venv](lesson-13-modules-pip-venv/) |
| 14 | Web APIs with `requests` | [lesson-14-web-apis](lesson-14-web-apis/) |
| 15 | Classes: Understanding SDK Objects | [lesson-15-classes](lesson-15-classes/) |
| 16 | 🛠️ Project #2: AI-Assisted Log Analyzer | [lesson-16-project-log-analyzer](lesson-16-project-log-analyzer/) |
| 17 | AWS Setup and boto3 Basics | [lesson-17-aws-boto3-basics](lesson-17-aws-boto3-basics/) |
| 18 | boto3 Hands-On: S3 and EC2 | [lesson-18-boto3-s3-ec2](lesson-18-boto3-s3-ec2/) |
| 19 | Google Cloud with Python: Cloud Storage and Compute Engine | [lesson-19-google-cloud-python](lesson-19-google-cloud-python/) |
| 20 | 🛠️ Project #3: Multi-Cloud Backup Sync | [lesson-20-project-multicloud-sync](lesson-20-project-multicloud-sync/) |

## Conventions
- Commits: `lesson-NN: short description`
- **Never commit passwords, API keys or cloud credentials** — keep them in a local `.env` file (it is gitignored)

## License
MIT
