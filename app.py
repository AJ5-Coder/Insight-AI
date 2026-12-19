import streamlit as st
import plotly.express as px

from services.data_service import (
    load_data,
    get_summary,
    apply_filters,
    group_sales,
    analyze_sales
)

from services.llm_service import understand_question


st.set_page_config(
    page_title="InsightAI",
    page_icon="📊",
    layout="wide"
)

df = load_data("data/sales.csv")

st.title("InsightAI")

st.caption(
    "AI-powered business intelligence and data analytics"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"${df['revenue'].sum():,.2f}"
)

col2.metric(
    "Units Sold",
    int(df["quantity"].sum())
)

col3.metric(
    "Products",
    df["product"].nunique()
)

col4.metric(
    "Regions",
    df["region"].nunique()
)

st.divider()

with st.expander("View Dataset"):
    st.dataframe(df, use_container_width=True)

st.subheader("Ask your data")

question = st.text_input(
    "Enter your question",
    placeholder="Which product generated the most revenue?"
)

if st.button("Analyze") and question.strip():

    try:

        with st.spinner("Analyzing your question..."):
            intent = understand_question(question, df)

        with st.expander("View AI-generated query"):
            st.json(intent)

        action = intent.get("action")

        if action == "summary":

            st.json(get_summary(df))

        elif action == "sales":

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

                st.warning("No matching records found.")

            elif group_by is not None:

                if metric == "both":

                    st.warning(
                        "Please specify quantity or revenue."
                    )

                else:

                    result = group_sales(
                        filtered_df,
                        group_by,
                        metric,
                        sort
                    )

                    st.subheader("Analysis Results")

                    st.dataframe(
                        result,
                        use_container_width=True
                    )

                    fig = px.bar(
                        result,
                        x=group_by,
                        y=metric,
                        color=group_by,
                        title=f"{metric.title()} by {group_by.title()}"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

            else:

                result = analyze_sales(filtered_df)

                col1, col2 = st.columns(2)

                if metric in ["quantity", "both"]:

                    col1.metric(
                        "Total Quantity",
                        result["total_quantity"]
                    )

                if metric in ["revenue", "both"]:

                    col2.metric(
                        "Total Revenue",
                        f"${result['total_revenue']:,.2f}"
                    )

                st.subheader("Matching Transactions")

                st.dataframe(
                    filtered_df,
                    use_container_width=True
                )

        else:

            st.warning("This question is not supported yet.")

    except Exception as error:

        st.error(f"Could not process question: {error}")