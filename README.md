<p>
<picture>
  <source media="(max-width: 1011px)" srcset="assets/hero-narrow.svg">
  <img src="assets/hero.svg" width="100%" alt="Gujuri Alekha, Data Scientist & AI / ML Engineer. Chart: Walmart sales of one grocery product and the StockWise four-week forecast with its 80% band.">
</picture>
</p>

<a href="https://gujurialekha.github.io/my_documents/resume/gujuri_alekha_resume.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-resume-dark.svg"><img src="assets/button-resume-light.svg" height="44" alt="Resume"></picture></a>
<a href="https://gujurialekha.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-portfolio-dark.svg"><img src="assets/button-portfolio-light.svg" height="44" alt="Portfolio"></picture></a>
<a href="https://www.linkedin.com/in/gujurialekha/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-linkedin-dark.svg"><img src="assets/button-linkedin-light.svg" height="44" alt="LinkedIn"></picture></a>
<a href="mailto:gujurialekha@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-email-dark.svg"><img src="assets/button-email-light.svg" height="44" alt="Email"></picture></a>

I'm Gujuri Alekha, a data scientist in Bengaluru. I take machine-learning models from a rough problem statement to a service someone else can call, and stay with them through integration, release and whatever breaks afterwards.

**Associate Data Scientist at Trinity Mobility.** Open to AI/ML and data science roles.

## Projects

<p align="center">
<a href="https://github.com/gujurialekha/StockWise-Inventory-Decision-Support"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-stockwise-dark.svg"><img src="assets/card-stockwise-light.svg" width="420" alt="StockWise: weekly demand forecasts and order suggestions for 100 products. 12 models compared. Worked example: 65 available, target 105, order 40."></picture></a>
<a href="https://github.com/gujurialekha/resume-parser"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-resume-parser-dark.svg"><img src="assets/card-resume-parser-light.svg" width="420" alt="resume-parser: turns PDF resumes into searchable fields in SQLite. Prototype."></picture></a>
<a href="https://github.com/gujurialekha/Face-Mask-Detection-Using-YoloV5-Model"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-face-mask-dark.svg"><img src="assets/card-face-mask-light.svg" width="420" alt="Face-mask detection: YOLOv5s, fine-tuned to find faces with and without masks. 0.871 mAP@0.5."></picture></a>
<a href="https://github.com/gujurialekha/End-to-End-Machine-Learning-Project"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-end-to-end-ml-dark.svg"><img src="assets/card-end-to-end-ml-light.svg" width="420" alt="End-to-End ML: six regressors compared, then served through a Flask form."></picture></a>
</p>

- **[StockWise](https://github.com/gujurialekha/StockWise-Inventory-Decision-Support)** takes you from demand forecast to order in a Streamlit app, under an Apache-2.0 licence.
- **[resume-parser](https://github.com/gujurialekha/resume-parser)** comes with a Streamlit interface and an MIT licence.
- **[Face-mask detection](https://github.com/gujurialekha/Face-Mask-Detection-Using-YoloV5-Model)** scores 0.871 mAP@0.5 on 290 validation images.
- **[End-to-End ML](https://github.com/gujurialekha/End-to-End-Machine-Learning-Project)** predicts a student's maths score from a web form.

Smaller work: [image classifiers](https://github.com/gujurialekha/Computer-Vision-Object-Detection) (ResNet50, a CNN for jellyfish species, a CIFAR-10 baseline) and [NLP notebooks](https://github.com/gujurialekha/Natural-Language-Processing) (text cleaning to TF-IDF, step by step).

## At work

<p align="center">
<a href="https://gujurialekha.github.io/projects/smart-irrigation-pipeline/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-irrigation-dark.svg"><img src="assets/card-irrigation-light.svg" width="420" alt="Smart Irrigation case study: three chained models behind one FastAPI request."></picture></a>
<a href="https://gujurialekha.github.io/projects/ml-composer-platform/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-composer-dark.svg"><img src="assets/card-composer-light.svg" width="420" alt="ML Composer case study: a no-code platform for training and judging models."></picture></a>
</p>

The code is private, so the cards open case studies. Open a project below to see what I built.

<details open>
<summary><b>Smart Irrigation</b></summary>

Three chained models that forecast soil and weather, decide whether to irrigate, and predict for how long. One FastAPI request returns the whole decision. Alerts reach the city command centre with a short AI-written summary of what triggered them. The summaries use retrieval (RAG), so they stay tied to real data; my [AI Lab](https://gujurialekha.github.io/#ai-lab) shows how.

</details>

<details>
<summary><b>ML Composer</b></summary>

A no-code platform for training and judging models. I built the model registry workflow, a reusable single-click deployment module, and the automated test and coverage gate for its Flask service.

</details>

<details>
<summary><b>Smart Energy</b></summary>

A simulation engine that generates synthetic load curves, peaks and faults for training demand and fault-detection models. [Read the case study](https://gujurialekha.github.io/projects/smart-energy-grid-simulation/).

</details>

## Open source

- **[oemof-demand #86](https://github.com/oemof/oemof-demand/pull/86):** proposed support for older NumPy and pandas versions. Closed without merging, February 2026.
- **[darts #2751](https://github.com/unit8co/darts/issues/2751):** reported that saved TFT models could not predict after loading under PyTorch 2.6 and later. Closed as completed.

Issues and pull requests are welcome on my repositories. In resume-parser, DOCX support and labelled test documents are good places to start.

## How I work

- **Report the result you got.** In StockWise, a simple last-week baseline beat my models on the final test weeks. The README says so, and nothing was retuned afterwards.
- **Say what doesn't work yet.** Prototypes are labelled as prototypes, and numbers appear only once they are measured.
- **Explain the decision.** Operators get a decision and the reason for it.
- **Let a script do the checking.** [A small check](scripts/check.py) tests this page's links every week.

## Writing

- [White noise and random walks in time series analysis](https://gujurialekha.github.io/blog/time-series/03-white-noise-and-random-walks.html) · 18 Oct 2026
- [Stationarity in time series analysis](https://gujurialekha.github.io/blog/time-series/02-stationarity.html) · 11 Oct 2026
- [Time series analysis and decomposition](https://gujurialekha.github.io/blog/time-series/01-time-series-analysis.html) · 4 Oct 2026

More on the [blog](https://gujurialekha.github.io/blog/).

## Tools

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tools-models-dark.svg"><img src="assets/tools-models-light.svg" width="420" alt="Models: scikit-learn, LightGBM, TensorFlow, YOLOv5, Forecasting, LLM summaries."></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/tools-services-dark.svg"><img src="assets/tools-services-light.svg" width="420" alt="Services and data: Python, SQL, FastAPI, Flask, Streamlit, MLflow."></picture>
</p>

<details>
<summary><b>All tools</b></summary>

- **Models:** scikit-learn, LightGBM, TensorFlow, Keras, YOLOv5, SHAP, time-series forecasting, anomaly detection, LLM summaries, RAG pipelines, agentic workflows, prompt design
- **Services and data:** Python, SQL, FastAPI, Pydantic, Flask, Streamlit, MLflow, Evidently AI, GitHub Actions, uv, pandas, NumPy, PySpark, Delta Lake, Parquet, Neo4j

</details>

## Next

**docparse** (planned) grows resume-parser into a document-processing service. Labelled test documents and an accuracy script come first, then an API and an LLM extractor to compare against the rules.

## Background

- **MCA, Machine Learning & AI:** Lovely Professional University, 2025–2027 (in progress)
- **B.Sc. Physics:** Science Degree College, Kukudakhandi, 2018–2021
- **Certifications (2023):** IABAC Certified Data Scientist · NASSCOM FutureSkills Prime Certified Data Scientist · DataMites Data Science Immersive

More on [Kaggle](https://www.kaggle.com/gujurialekha).
