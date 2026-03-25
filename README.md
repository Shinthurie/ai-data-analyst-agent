# AI Data Analyst Agent

An AI-powered CLI Data Analyst Agent that allows users to analyze datasets using natural language queries.
This project combines rule-based logic with a local LLM to perform intelligent tool selection and generate human-like insights.

---

## Overview

Analyzing datasets typically requires technical skills such as Python, SQL, or data visualization tools.

This project solves that problem by building an **AI agent** that:

* understands user questions in natural language
* selects the correct analytical tool
* executes it on the dataset
* returns clear, human-like explanations

---

## Key Features

* 📂 Load CSV datasets
* 💬 Ask questions in natural language
* 🧠 Hybrid decision system (Rule-based + LLM)
* 📊 Dataset summary generation
* 📈 Histogram generation for numeric columns
* 📊 Bar charts for categorical columns
* 🔗 Correlation analysis
* 💡 Automatic insight generation
* 🧾 Missing value detection
* 🧠 Basic conversational memory
* ⚡ Local LLM integration using Ollama (Llama3)

---

## Tech Stack

* Python
* Pandas
* Matplotlib / Seaborn
* LangChain
* Ollama (Llama3)

---

## Project Structure

ai-data-analyst-agent/
├── app.py
├── ai_helper.py
├── data_tools.py
├── requirements.txt
├── README.md
├── sample_data/
│   └── titanic.csv
├── screenshots/

---

## How It Works

1. Load a dataset (CSV)
2. Ask a question in natural language
3. Agent decides the correct tool:

   * summary
   * correlation
   * histogram
   * bar chart
   * insights
4. Tool executes on dataset
5. AI generates a clear explanation of results

---

## Example Queries

show columns
show summary
show missing values

ai what does this dataset contain?

agent give me key insights
agent show correlation between numeric columns
agent show distribution of age
agent show bar chart of sex

---

## 📸 Demo

### Startup

![Startup](screenshots/start.png)

### Navigation

![Navigation](screenshots/Navigation.png.png)

### Questions

![questions](screenshots/Normal.png)
![questions](screenshots/AI.png)
![questions](screenshots/Agent.png)

### Barchart

![Barchart](screenshots/sex_bar.png)

---

## Installation

git clone https:/shinthurie/github.com//ai-data-analyst-agent.git
cd ai-data-analyst-agent
pip install -r requirements.txt

---

## Run the Project

python app.py

---

## Key Design Decisions

* Used hybrid routing (rules + LLM) to reduce hallucination
* Implemented fallback logic for reliability
* Designed modular tools for scalability
* Kept system lightweight with local LLM (Ollama)

---

## Future Improvements

* Web interface (Streamlit / FastAPI)
* More advanced memory system
* Dynamic tool creation
* Better column understanding (NER-based)
* Multi-step agent workflows (LangGraph)

---

## Why I Built This

This project was built to gain hands-on experience in:

* AI agents
* tool-based reasoning
* local LLM integration
* building real-world AI applications

---

## 👤 Author
Shinthurie M
BSc (Hons) in AI
