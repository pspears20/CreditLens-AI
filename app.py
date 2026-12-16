
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CreditLens AI",
    page_icon="📊",
    layout="wide"
)

st.title("CreditLens AI")
st.caption("AI-Assisted Credit Underwriting Platform")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Overview",
        "Borrower Information",
        "Financial Analysis",
        "Downside Stress Testing",
        "AI Credit Analysis",
        "Credit Memorandum"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Developed by Peyton Spears")

if "financials" not in st.session_state:
    st.session_state.financials = None

if page == "Overview":

    st.header("Intelligent Credit Underwriting")

    st.write(
        "Combining financial analysis, interactive stress "
        "testing and artificial intelligence."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Financial Analysis", "Automated")
    col2.metric("Stress Testing", "Interactive")
    col3.metric("AI Integration", "Gemini")

elif page == "Borrower Information":

    st.header("Borrower Information")

    company_name = st.text_input(
        "Company Name",
        value=st.session_state.get(
            "company_name", "Midwest Manufacturing Inc."
        )
    )

    st.session_state.company_name = company_name

    company_profile = st.text_area(
        "Qualitative Business Information",
        value=st.session_state.get("company_profile", ""),
        height=200,
        placeholder="Industry, management, customers, collateral..."
    )

    st.session_state.company_profile = company_profile

    uploaded_file = st.file_uploader(
        "Upload Borrower Financials",
        type=["xlsx"]
    )

    if uploaded_file is not None:

        try:

            df = pd.read_excel(uploaded_file)
            df["Metric"] = df["Metric"].str.strip()

            financials = df.set_index("Metric")
            financials = financials.apply(pd.to_numeric)

            required = [
                "Revenue",
                "EBITDA",
                "Total Debt",
                "Interest Expense",
                "Current Assets",
                "Current Liabilities"
            ]

            missing = [
                item for item in required
                if item not in financials.index
            ]

            if missing:
                st.error(f"Missing financial metrics: {missing}")
            else:
                st.session_state.financials = financials
                st.success("Financial information uploaded successfully!")

        except Exception as error:
            st.error(f"Unable to read spreadsheet: {error}")

    if st.session_state.financials is not None:
        st.dataframe(st.session_state.financials)

elif page == "Financial Analysis":

    st.header("Financial Analysis")

    if st.session_state.financials is None:

        st.warning("Upload borrower financials first.")

    else:

        financials = st.session_state.financials

        revenue = financials.loc["Revenue"]
        ebitda = financials.loc["EBITDA"]
        debt = financials.loc["Total Debt"]
        interest = financials.loc["Interest Expense"]

        ratios = pd.DataFrame({
            "EBITDA Margin (%)":
                ebitda / revenue.replace(0, float("nan")) * 100,

            "Debt / EBITDA":
                debt / ebitda.where(ebitda > 0),

            "Interest Coverage":
                ebitda / interest.where(interest > 0),

            "Current Ratio":
                financials.loc["Current Assets"] /
                financials.loc["Current Liabilities"].replace(
                    0, float("nan")
                )
        })

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Revenue", f"${revenue.iloc[-1]/1e6:.2f}M")
        col2.metric("EBITDA", f"${ebitda.iloc[-1]/1e6:.2f}M")
        col3.metric("Total Debt", f"${debt.iloc[-1]/1e6:.2f}M")
        col4.metric(
            "Leverage",
            f"{ratios['Debt / EBITDA'].iloc[-1]:.2f}x"
        )

        st.subheader("Historical Financial Ratios")

        st.dataframe(ratios.round(2))

        st.subheader("Revenue and EBITDA Trends")

        st.line_chart(
            pd.DataFrame({
                "Revenue": revenue,
                "EBITDA": ebitda
            })
        )

        st.subheader("Historical Leverage")

        st.line_chart(ratios["Debt / EBITDA"])

elif page == "Downside Stress Testing":

    st.header("Downside Stress Testing")

    if st.session_state.financials is None:

        st.warning("Upload borrower financials first.")

    else:

        financials = st.session_state.financials

        ebitda = financials.loc["EBITDA"].iloc[-1]
        debt = financials.loc["Total Debt"].iloc[-1]
        interest = financials.loc["Interest Expense"].iloc[-1]

        decline = st.slider(
            "EBITDA Decline (%)", 0, 90, 20, 5
        )

        stressed_ebitda = ebitda * (1 - decline / 100)

        if ebitda <= 0 or interest <= 0:

            st.warning(
                "This stress test requires positive EBITDA "
                "and interest expense."
            )

        else:

            leverage = debt / stressed_ebitda
            coverage = stressed_ebitda / interest

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Stressed EBITDA",
                f"${stressed_ebitda/1e6:.2f}M",
                f"-{decline}%"
            )

            col2.metric(
                "Stressed Leverage",
                f"{leverage:.2f}x"
            )

            col3.metric(
                "Interest Coverage",
                f"{coverage:.2f}x"
            )

            st.bar_chart(pd.DataFrame({
                "EBITDA": {
                    "Base Case": ebitda,
                    "Downside Case": stressed_ebitda
                }
            }))

            if coverage < 1.5:
                st.error("Illustrative Coverage Risk: HIGH")
            elif coverage < 3:
                st.warning("Illustrative Coverage Risk: MODERATE")
            else:
                st.success("Illustrative Coverage Risk: LOW")

            st.caption(
                "Debt and interest expense held constant. "
                "Risk thresholds are illustrative."
            )

else:

    st.header(page)
    st.info("This section is under development.")

st.divider()

st.caption(
    "Educational project | Use fictional or public data only | "
    "Independent human review required"
)

