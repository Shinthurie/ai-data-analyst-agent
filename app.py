from ai_helper import ask_ai, decide_action
from data_tools import (
    load_dataset,
    dataset_summary,
    column_names,
    detect_column_types,
    missing_values,
    create_histogram,
    create_bar_chart,
    generate_basic_insights,
    correlation_analysis,
    extract_column_from_query
)

print("=== AI Data Analyst Agent ===")

# Load dataset
path = input("Enter dataset path: ").strip()

try:
    df = load_dataset(path)
except Exception as e:
    print(f"Error loading dataset: {e}")
    exit()

numeric_cols, categorical_cols = detect_column_types(df)

print("\nDataset loaded successfully.")
print("\nColumns:")
print(column_names(df))

print("\nNumeric Columns:")
print(numeric_cols)

print("\nCategorical Columns:")
print(categorical_cols)

print("\nMissing Values:")
print(missing_values(df))

print("\nYou can ask:")
print("- show columns")
print("- show summary")
print("- show missing values")
print("- ai <your question>")
print("- agent <your question>")
print("- exit")

while True:
    question = input("\nAsk a question: ").strip()

    if not question:
        print("Please enter a question.")
        continue

    lower_q = question.lower()

    if lower_q == "exit":
        print("Exiting assistant...")
        break

    elif lower_q == "show columns":
        print(column_names(df))

    elif lower_q == "show summary":
        print(dataset_summary(df).round(2))

    elif lower_q == "show missing values":
        print(missing_values(df))

    elif lower_q.startswith("ai "):
        real_question = question[3:].strip()

        context = (
            f"Columns: {column_names(df)}\n\n"
            f"Summary:\n{dataset_summary(df).round(2).to_string()}\n\n"
            f"Missing Values:\n{missing_values(df).to_string()}"
        )

        answer = ask_ai(context, real_question)
        print("\nAI Answer:")
        print(answer)

    elif lower_q.startswith("agent "):
        real_question = question[6:].strip()

        summary = (
            f"Columns: {column_names(df)}\n"
            f"Numeric Columns: {numeric_cols}\n"
            f"Categorical Columns: {categorical_cols}\n"
            f"Summary:\n{dataset_summary(df).round(2).to_string()}"
        )

        action = decide_action(summary, real_question)
        print(f"\n[Agent Decision] -> {action}")

        result = None

        try:
            if action == "correlation":
                result = correlation_analysis(df)

            elif action == "summary":
                result = dataset_summary(df).round(2)

            elif action == "insights":
                result = generate_basic_insights(df, numeric_cols, categorical_cols)

            elif action == "histogram":
                column = extract_column_from_query(real_question, numeric_cols)
                if column:
                    filename = create_histogram(df, column)
                    result = f"Histogram created for '{column}' and saved as '{filename}'."
                else:
                    result = f"No valid numeric column found in the query. Available numeric columns: {numeric_cols}"

            elif action == "bar_chart":
                column = extract_column_from_query(real_question, categorical_cols)
                if column:
                    filename = create_bar_chart(df, column)
                    result = f"Bar chart created for '{column}' and saved as '{filename}'."
                else:
                    result = f"No valid categorical column found in the query. Available categorical columns: {categorical_cols}"

            else:
                result = "I could not determine a valid action, so I used dataset summary as fallback.\n\n" + str(dataset_summary(df).round(2))

        except Exception as e:
            result = f"An error occurred while executing the tool: {e}"

        answer = ask_ai(str(result), real_question)

        print("\n[Agent Response]")
        print(answer)

    else:
        print("Sorry, I don't understand that question.")