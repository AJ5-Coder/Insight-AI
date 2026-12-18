from services.data_service import (
    load_data,
    get_summary,
    apply_filters,
    group_sales,
    analyze_sales
)

from services.llm_service import understand_question

df = load_data("data/sales.csv")

while True:

    question = input("\nAsk AI about your dataset: ")

    if question.lower() == "exit":
        break

    try:

        intent = understand_question(question, df)

        print("\nDetected Intent:")
        print(intent)

        action = intent.get("action")

        if action == "summary":
            print(get_summary(df))
            continue

        if action != "sales":
            print("Unsupported question.")
            continue

        filters = intent["filters"]
        metric = intent["metric"]
        group_by = intent["group_by"]
        sort = intent["sort"]

        if not isinstance(filters, list):
            raise ValueError("Invalid filters")

        if metric not in ["quantity", "revenue", "both"]:
            raise ValueError("Invalid metric")

        if sort not in ["asc", "desc", None]:
            raise ValueError("Invalid sorting option")

        filtered_df = apply_filters(df, filters)

        if filtered_df.empty:
            print("No matching records found.")
            continue

        if group_by is not None:

            if metric == "both":
                print("Please specify quantity or revenue.")
                continue

            result = group_sales(
                filtered_df,
                group_by,
                metric,
                sort
            )

            print("\nGrouped Results:")
            print(result.to_string(index=False))

        else:

            result = analyze_sales(filtered_df)

            if metric in ["quantity", "both"]:
                print(
                    "Total Quantity:",
                    result["total_quantity"]
                )

            if metric in ["revenue", "both"]:
                print(
                    "Total Revenue:",
                    result["total_revenue"]
                )

            print("\nMatching Transactions:")
            print(filtered_df.to_string(index=False))

    except (ValueError, KeyError, TypeError, AttributeError) as error:

        print("Could not process question:", error)