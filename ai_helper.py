from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

chat_history = []
llm = OllamaLLM(model="llama3")

VALID_ACTIONS = ["summary", "correlation", "histogram", "bar_chart", "insights"]


def keyword_route(question: str):
    q = question.lower()

    if any(word in q for word in ["correlation", "relationship", "related", "affect"]):
        return "correlation"

    if any(word in q for word in ["histogram", "distribution", "spread"]):
        return "histogram"

    if any(word in q for word in ["bar chart", "countplot", "count plot", "category count"]):
        return "bar_chart"

    if any(word in q for word in ["summary", "overview", "describe"]):
        return "summary"

    if any(word in q for word in ["insight", "pattern", "analyze", "analysis", "key findings"]):
        return "insights"

    return None


def normalize_action(response: str):
    response = response.strip().lower()

    for action in VALID_ACTIONS:
        if action in response:
            return action

    return "summary"


def decide_action(summary, question):
    # Rule-based routing first
    routed = keyword_route(question)
    if routed:
        return routed

    prompt = PromptTemplate(
        input_variables=["summary", "question"],
        template="""
You are an AI Data Analyst.

Choose ONLY ONE action from this list:
- summary
- correlation
- histogram
- bar_chart
- insights

Rules:
- Return ONLY the action name
- No explanation
- If unsure, return summary

Dataset information:
{summary}

Question:
{question}

Answer:
"""
    )

    chain = prompt | llm
    response = chain.invoke({"summary": summary, "question": question})
    return normalize_action(response)


def ask_ai(data, question):
    global chat_history

    history_text = "\n".join(chat_history[-6:])

    prompt = PromptTemplate(
        input_variables=["data", "question", "history"],
        template="""
You are a professional data analyst.

IMPORTANT RULES:
- Use ONLY the provided data
- Do NOT invent values
- Do NOT assume statistics that are not shown
- If the available result is limited, clearly say so
- Be concise, clear, and factual

Conversation History:
{history}

Available Data / Tool Result:
{data}

User Question:
{question}

Answer:
"""
    )

    chain = prompt | llm
    response = chain.invoke({
        "data": data,
        "question": question,
        "history": history_text
    })

    final_response = response.strip()

    chat_history.append(f"User: {question}")
    chat_history.append(f"AI: {final_response}")

    return final_response