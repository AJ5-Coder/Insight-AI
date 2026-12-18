import pandas as pd


def load_data(file_path):
    df = pd.read_csv(file_path)

    df["revenue"] = df["quantity"] * df["price"]

    return df


def get_summary(df):
    return {
        "total_rows": len(df),
        "columns": df.columns.tolist(),
        "missing_values": int(df.isnull().sum().sum())
    }


def calculate_revenue(df):
    return float(df["revenue"].sum())


def filter_data(df, column, value):
    filtered_df = df[
        df[column].astype(str).str.lower() == value.lower()
    ]

    return filtered_df


def analyze_sales(df):
    return {
        "total_quantity": int(df["quantity"].sum()),
        "total_revenue": float(df["revenue"].sum()),
        "transactions": df.to_dict(orient="records")
    }
def apply_filters(df, filters):
    filtered_df = df.copy()

    allowed_columns = [
        "category", "product", "region", "date"
    ]

    for item in filters:
        column = item["column"]
        value = item["value"]

        if column not in allowed_columns:
            raise ValueError("Invalid filter column")

        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid filter value")

        filtered_df = filter_data(
            filtered_df, column, value
        )


    return filtered_df
def group_sales(df, group_by, metric, sort=None):

    allowed_groups = [
        "product", "category", "region", "date"
    ]

    allowed_metrics = [
        "quantity", "revenue"
    ]

    if group_by not in allowed_groups:
        raise ValueError("Invalid grouping column")

    if metric not in allowed_metrics:
        raise ValueError("Invalid metric")

    result = df.groupby(group_by)[metric].sum()

    if sort == "desc":
        result = result.sort_values(ascending=False)

    elif sort == "asc":
        result = result.sort_values(ascending=True)

    return result.reset_index()