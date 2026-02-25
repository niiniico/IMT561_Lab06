import pandas as pd
import streamlit as st

from src.charts import plot_response_hist, plot_borough_bar


def header_metrics(df: pd.DataFrame) -> None:
    """Rendering header metrics. Placeholder values are intentional."""
    c1, c2, c3 = st.columns(3)

    # TODO (IN-CLASS): Replace these placeholders with real metrics from df
    # Suggestions:
    # - Total complaints (len(df))
    # - Median response time
    # - % from Web vs Phone vs App (pick one)

    total_complaints = len(df)

    # assumes response_days was already created during data cleaning
    median_response_days = df['response_time_days'].median()
    if df.empty:
        most_common_complaints = 'N/A'
    else:
        most_common_complaints = df['complaint_type'].mode().iloc[0]
    with c1:
        st.metric("Total complaints", value=f'{total_complaints:,}')
    with c2:
        if pd.isna(median_response_days):
            st.metric(label='Median response time (days)', value='N/A')
        else:
            st.metric(label='Median response time (days)', value=f'{median_response_days:.1f}')
    with c3:
        st.metric("Most common complaint", value=most_common_complaints)


def body_layout_tabs(df: pd.DataFrame) -> None:
    """Tabs layout with 3 default tabs."""
    t1, t2, t3 = st.tabs(["Distribution", "By Borough", "Table"])

    with t1:
        st.subheader("Response Time Distribution")
        plot_response_hist(df)

        # TODO (IN-CLASS): Add a short interpretation sentence under the chart
        if len(df) == 0:
            st.caption("Since no rows match the current filters, there is nothing to display.")
        else:
            median_days = df["response_time_days"].median()
            st.caption(f"This chart shows the distribution of response times for the filtered complaints. "
                       f"The median response time in the current view is about {median_days:.2f} days.")

    with t2:
        st.subheader("Median Response Time by Borough")
        plot_borough_bar(df)

        # TODO (IN-CLASS): Add a second view here (e.g., count by borough)
        st.subheader("Complaint Count by Borough")

        if len(df) == 0:
            st.info("No rows match the current filters.")
        else:
            borough_counts = (df["borough"].value_counts().sort_values(ascending=False))
            st.bar_chart(borough_counts)

    with t3:
        st.subheader("Filtered Rows")
        st.dataframe(df, use_container_width=True, height=480)

        # TODO (OPTIONAL): Add st.download_button to export filtered rows
        csv_data = df.to_csv(index=False).encode("utf-8")
        st.download_button(label="Download Filtered Rows (CSV)", data=csv_data, file_name="filtered_311_rows.csv", mime="text/csv",)
