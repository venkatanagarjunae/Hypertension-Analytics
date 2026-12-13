# Import required libraries
import streamlit as st
import pandas as pd
import plotly.express as px

# Configure the application
st.set_page_config(
    page_title="Hypertension Risk Analytics",
    page_icon="🩺",
    layout="wide"
)

# Load the cleaned dataset
df = pd.read_csv("data/hypertension_dataset_cleaned.csv")

# Application title
st.markdown("""
    <div style="
        background: linear-gradient(120deg, #172554, #2563EB);
        padding: 25px 30px;
        border-radius: 12px;
        color: white;
        margin-bottom: 15px;
        text-align: center;
    ">
        <h1 style="color: white; font-size: 32px; padding: 0;">
            Hypertension Risk Analytics
        </h1>
        <p style="font-size: 17px; margin-bottom: 0;">
            Interactive Health Analytics & Decision-Support Dashboard
        </p>
    </div>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Section",
    ["Data Overview", "Interactive Visualisation"]
)

# Application sections
if page == "Data Overview":
    st.header("Data Overview")

    st.subheader("Population Summary")

    # Calculate population metrics
    total_patients = len(df)
    hypertension_prevalence = (df["Hypertension"] == "Yes").mean() * 100
    average_age = df["Age"].mean()
    average_bmi = df["BMI"].mean()

    # Create four summary cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Patients",
        f"{total_patients:,}",
        border=True
    )

    col2.metric(
        "Hypertension Prevalence",
        f"{hypertension_prevalence:.2f}%",
        border=True
    )

    col3.metric(
        "Average Age",
        f"{average_age:.2f} Years",
        border=True
    )

    col4.metric(
        "Average BMI",
        f"{average_bmi:.2f} kg/m²",
        border=True
    )

    st.divider()

    st.subheader("Population Distribution")

    # Create two columns for charts
    chart1, chart2 = st.columns(2)

    # Hypertension distribution
    with chart1:

        hypertension_counts = df["Hypertension"].value_counts().reset_index()
        hypertension_counts.columns = ["Hypertension", "Count"]

        fig1 = px.pie(
            hypertension_counts,
            names="Hypertension",
            values="Count",
            title="Hypertension Distribution",
            hole=0.55,
            color="Hypertension",
            color_discrete_map={
                "Yes": "#EF4444",
                "No": "#2563EB"
            }
        )

        fig1.update_traces(textinfo="percent+label")

        st.plotly_chart(fig1, use_container_width=True)

    # Gender distribution
    with chart2:

        gender_counts = df["Gender"].value_counts().reset_index()
        gender_counts.columns = ["Gender", "Count"]

        fig2 = px.bar(
            gender_counts,
            x="Gender",
            y="Count",
            title="Gender Distribution",
            color="Gender",
            text="Count",
            color_discrete_map={
                "Female": "#EC4899",
                "Male": "#0EA5E9"
            }
        )

        fig2.update_traces(textposition="outside")

        fig2.update_layout(
            showlegend=False,
            xaxis_title="Gender",
            yaxis_title="Number of Patients",
            yaxis_range=[0, gender_counts["Count"].max() * 1.2]
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.divider()
    st.subheader("Cleaned Dataset Preview")

    # Allow users to select the number of records
    number_of_rows = st.selectbox(
        "Select the number of records to display",
        [5, 10, 20, 50, 100],
        index=1
    )

    # Display selected records
    st.dataframe(
        df.head(number_of_rows),
        use_container_width=True,
        hide_index=True
    )

    # Display dataset information
    with st.expander("Dataset Information"):

        st.write("Total Records:", df.shape[0])
        st.write("Total Variables:", df.shape[1])

        st.write(
            "Numerical Variables:",
            len(df.select_dtypes(include="number").columns)
        )

        st.write(
            "Categorical Variables:",
            len(df.select_dtypes(exclude="number").columns)
        )

        st.write("Missing Values:", df.isnull().sum().sum())
        st.write("Duplicate Records:", df.duplicated().sum())

    # Display descriptive statistics
    with st.expander("Descriptive Statistics"):

        st.dataframe(
            df.describe().T.round(2),
            use_container_width=True
        )

    st.divider()

elif page == "Interactive Visualisation":
    st.header("Interactive Visualisation")

    st.write(
        "Explore the relationship between hypertension "
        "and selected population characteristics."
    )

    st.subheader("Filter Population")

    # Create three columns for filters
    filter1, filter2, filter3 = st.columns(3)
    filter4, filter5 = st.columns(2)
    with filter1:
        selected_gender = st.multiselect(
            "Select Gender",
            options=["Male", "Female"],
            default=["Male", "Female"]
        )

    with filter2:
        selected_age = st.multiselect(
            "Select Age Group",
            options=["18-39", "40-59", "60-89"],
            default=["18-39", "40-59", "60-89"]
        )

    with filter3:
        selected_activity = st.multiselect(
            "Select Physical Activity",
            options=["Sedentary", "Light", "Moderate", "Active"],
            default=["Sedentary", "Light", "Moderate", "Active"]
        )

    with filter4:
        selected_bmi = st.multiselect(
            "Select BMI Category",
            options=["Underweight", "Normal Weight",
                     "Overweight", "Obese"],
            default=["Underweight", "Normal Weight",
                     "Overweight", "Obese"]
        )

    with filter5:
        selected_family = st.multiselect(
            "Select Family History",
            options=["No", "Yes"],
            default=["No", "Yes"]
        )

    # Apply selected filters
    filtered_df = df[
        (df["Gender"].isin(selected_gender)) &
        (df["Age_Group"].isin(selected_age)) &
        (df["Physical_Activity"].isin(selected_activity)) &
        (df["BMI_Category"].isin(selected_bmi)) &
        (df["Family_History_HTN"].isin(selected_family))
    ]

    # Handle empty filter results
    if filtered_df.empty:
        st.warning("No records match the selected filters.")
        st.stop()

    st.success(f"Displaying {len(filtered_df):,} of {len(df):,} patients.")

    # Display filtered patient records
    with st.expander("View Filtered Dataset", expanded=True):

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.subheader("Filtered Population Summary")

    # Calculate filtered population metrics
    filtered_total = len(filtered_df)
    hypertension_cases = (filtered_df["Hypertension"] == "Yes").sum()
    filtered_prevalence = (hypertension_cases / filtered_total) * 100

    # Display summary metrics
    m1, m2, m3 = st.columns(3)

    m1.metric("Selected Patients", f"{filtered_total:,}", border=True)

    m2.metric("Hypertension Cases", f"{hypertension_cases:,}", border=True)

    m3.metric("Hypertension Prevalence",
              f"{filtered_prevalence:.2f}%", border=True)

    st.divider()

    st.subheader("Hypertension Analysis")

    # Create two columns for charts
    chart3, chart4 = st.columns(2)

    # Age and hypertension
    with chart3:

        age_analysis = filtered_df.groupby(
            "Age_Group"
        )["Hypertension_Encoded"].mean().reset_index()

        age_analysis["Prevalence"] = (
            age_analysis["Hypertension_Encoded"] * 100
        )

        fig3 = px.bar(
            age_analysis,
            x="Age_Group",
            y="Prevalence",
            title="Hypertension Prevalence by Age Group",
            color="Age_Group",
            text_auto=".2f",
            color_discrete_sequence=["#60A5FA", "#2563EB", "#1E3A8A"],
            category_orders={
                "Age_Group": ["18-39", "40-59", "60-89"]
            }
        )

        fig3.update_layout(
            showlegend=False,
            xaxis_title="Age Group",
            yaxis_title="Hypertension Prevalence (%)",
            yaxis_range=[0, 100]
        )

        fig3.update_traces(
            texttemplate="%{y:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        st.plotly_chart(fig3, use_container_width=True)

    # BMI and hypertension
    with chart4:

        fig4 = px.box(
            filtered_df,
            x="Hypertension",
            y="BMI",
            color="Hypertension",
            title="BMI Distribution by Hypertension Status",
            color_discrete_map={
                "No": "#2563EB",
                "Yes": "#EF4444"
            },
            category_orders={
                "Hypertension": ["No", "Yes"]
            }
        )

        fig4.update_layout(
            showlegend=False,
            xaxis_title="Hypertension",
            yaxis_title="BMI (kg/m²)"
        )

        st.plotly_chart(fig4, use_container_width=True)

    # Create second row of charts
    chart5, chart6 = st.columns(2)

    # Physical activity and hypertension
    with chart5:

        activity_analysis = filtered_df.groupby(
            "Physical_Activity"
        )["Hypertension_Encoded"].mean().reset_index()

        activity_analysis["Prevalence"] = (
            activity_analysis["Hypertension_Encoded"] * 100
        )

        fig5 = px.bar(
            activity_analysis,
            x="Prevalence",
            y="Physical_Activity",
            orientation="h",
            title="Hypertension Prevalence by Physical Activity",
            color="Physical_Activity",
            color_discrete_map={
                "Sedentary": "#EF4444",
                "Light": "#F59E0B",
                "Moderate": "#0EA5E9",
                "Active": "#10B981"
            },
            category_orders={
                "Physical_Activity": [
                    "Active", "Moderate", "Light", "Sedentary"
                ]
            }
        )

        fig5.update_traces(
            texttemplate="%{x:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        fig5.update_layout(
            showlegend=False,
            xaxis_title="Hypertension Prevalence (%)",
            yaxis_title="Physical Activity",
            xaxis_range=[0, 100]
        )

        st.plotly_chart(fig5, use_container_width=True)

    # Family history and hypertension
    with chart6:

        family_analysis = pd.crosstab(
            filtered_df["Family_History_HTN"],
            filtered_df["Hypertension"],
            normalize="index"
        ) * 100

        # Ensure both hypertension categories are available
        family_analysis = family_analysis.reindex(
            columns=["No", "Yes"],
            fill_value=0
        )

        family_analysis.columns.name = None

        family_analysis = family_analysis.reset_index()

        fig6 = px.bar(
            family_analysis,
            x="Family_History_HTN",
            y=["No", "Yes"],
            title="Hypertension Prevalence by Family History",
            barmode="stack",
            color_discrete_map={
                "No": "#2563EB",
                "Yes": "#EF4444"
            }
        )

        fig6.update_traces(
            texttemplate="%{y:.2f}%",
            textposition="inside"
        )

        fig6.update_layout(
            xaxis_title="Family History of Hypertension",
            yaxis_title="Percentage of Patients (%)",
            legend_title="Hypertension",
            yaxis_range=[0, 100]
        )

        st.plotly_chart(fig6, use_container_width=True)

    st.divider()