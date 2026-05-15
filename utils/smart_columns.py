from rapidfuzz import fuzz

# -----------------------------------
# SMART COLUMN DETECTION
# -----------------------------------

def detect_business_columns(df):

    # target business terms
    business_terms = {

        "sales": [
            "sales",
            "revenue",
            "income",
            "earnings",
            "turnover",
            "amount"
        ],

        "profit": [
            "profit",
            "net profit",
            "gross profit",
            "margin"
        ],

        "price": [
            "price",
            "cost",
            "rate",
            "value"
        ],

        "quantity": [
            "quantity",
            "qty",
            "units",
            "count"
        ],

        "date": [
            "date",
            "time",
            "day",
            "month",
            "year"
        ],

        "product": [
            "product",
            "item",
            "service",
            "category"
        ]
    }

    detected_columns = {}

    # loop through business types
    for business_type, keywords in business_terms.items():

        best_match = None

        best_score = 0

        # compare with dataset columns
        for column in df.columns:

            column_lower = column.lower()

            for keyword in keywords:

                score = fuzz.partial_ratio(
                    keyword,
                    column_lower
                )

                if score > best_score:

                    best_score = score

                    best_match = column

        # confidence threshold
        if best_score >= 70:

            detected_columns[business_type] = {

                "column": best_match,

                "score": best_score
            }

    return detected_columns