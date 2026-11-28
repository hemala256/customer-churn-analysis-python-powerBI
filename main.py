import pandas as pd
import numpy as np

print("Customer Churn Analysis Project")

data = pd.read_csv("Telco-Customer-Churn.csv")
print(data.head())

print(data.shape)

print(data.columns)

print(data.info())

print(data.describe())

print(data.isnull().sum())

print(data.duplicated().sum())

print(data["TotalCharges"].str.strip().eq("").sum())

blank_rows = data[data["TotalCharges"].str.strip() == ""]
print(blank_rows)
print(blank_rows[["customerID", "tenure", "MonthlyCharges", "TotalCharges", "Churn"]])

data["TotalCharges"] = pd.to_numeric(
    data["TotalCharges"].str.strip(),
    errors="coerce"
)
data["TotalCharges"] = data["TotalCharges"].fillna(0)
print(data["TotalCharges"].isnull().sum())
print(data["TotalCharges"].dtype)
print(data.isnull().sum())
print("Duplicate Rows:", data.duplicated().sum())
print(data.dtypes)

# Customer Overview

total_customers = len(data)
churned_customers = (data["Churn"] == "Yes").sum()
active_customers = (data["Churn"] == "No").sum()
churn_rate = (churned_customers / total_customers) * 100
print("Total Customers:", total_customers)
print("Active Customers:", active_customers)
print("Churned Customers:", churned_customers)
print("Churn Rate:", round(churn_rate, 2), "%")

# Customer Analysis by Gender

gender_count = data["gender"].value_counts()
print("Customer Count by Gender:")
print(gender_count)

# Customer Count by Contract

contract_count = data["Contract"].value_counts()
print("Customer Count by Contract:")
print(contract_count)

# Customer Count by Internet Service

internet_count = data["InternetService"].value_counts()
print("Customer Count by Internet Service:")
print(internet_count)

# Churn Analysis by Contract Type

contract_churn = pd.crosstab(
    data["Contract"],
    data["Churn"]
)
print("Churn Analysis by Contract Type:")
print(contract_churn)

# Churn Rate by Contract Type

contract_churn_rate = (
    data.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Contract Type:")
print(contract_churn_rate.round(2))

# Churn Analysis by Gender

gender_churn = pd.crosstab(
    data["gender"],
    data["Churn"]
)
print("Churn Analysis by Gender:")
print(gender_churn)

# Churn Rate by Gender

gender_churn_rate = (
    data.groupby("gender")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Gender:")
print(gender_churn_rate.round(2))

# Churn Analysis by Senior Citizen

senior_churn = pd.crosstab(
    data["SeniorCitizen"],
    data["Churn"]
)
print("Churn Analysis by Senior Citizen:")
print(senior_churn)

# Churn Rate by Senior Citizen

senior_churn_rate = (
    data.groupby("SeniorCitizen")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Senior Citizen:")
print(senior_churn_rate.round(2))

# Churn Analysis by Payment Method

payment_churn = pd.crosstab(
    data["PaymentMethod"],
    data["Churn"]
)
print("Churn Analysis by Payment Method:")
print(payment_churn)

# Churn Rate by Payment Method

payment_churn_rate = (
    data.groupby("PaymentMethod")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Payment Method:")
print(payment_churn_rate.round(2))

# Average Monthly Charges by Churn

monthly_charges_churn = data.groupby("Churn")["MonthlyCharges"].mean()
print("Average Monthly Charges by Churn:")
print(monthly_charges_churn.round(2))

# Average Total Charges by Churn

total_charges_churn = data.groupby("Churn")["TotalCharges"].mean()
print("Average Total Charges by Churn:")
print(total_charges_churn.round(2))

# Average Tenure by Churn

tenure_churn = data.groupby("Churn")["tenure"].mean()
print("Average Tenure by Churn:")
print(tenure_churn.round(2))

# Customer Distribution by Tenure Groups

data["TenureGroup"] = pd.cut(
    data["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months", "25-48 Months", "49-72 Months"]
)
tenure_group_count = data["TenureGroup"].value_counts().sort_index()
print("Customer Distribution by Tenure Groups:")
print(tenure_group_count)

# Customer Percentage by Tenure Group

tenure_group_percentage = (
    data["TenureGroup"].value_counts(normalize=True).sort_index() * 100
)
print("Customer Percentage by Tenure Group:")
print(tenure_group_percentage.round(2))

# Churn Analysis by Internet Service

internet_churn = pd.crosstab(
    data["InternetService"],
    data["Churn"]
)
print("Churn Analysis by Internet Service:")
print(internet_churn)

# Churn Rate by Internet Service

internet_churn_rate = (
    data.groupby("InternetService")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Internet Service:")
print(internet_churn_rate.round(2))

# Churn Analysis by Tech Support

tech_support_churn = pd.crosstab(
    data["TechSupport"],
    data["Churn"]
)
print("Churn Analysis by Tech Support:")
print(tech_support_churn)

# Churn Rate by Tech Support

tech_support_rate = (
    data.groupby("TechSupport")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Tech Support:")
print(tech_support_rate.round(2))

# Churn Analysis by Online Security

security_churn = pd.crosstab(
    data["OnlineSecurity"],
    data["Churn"]
)
print("Churn Analysis by Online Security:")
print(security_churn)

# Churn Rate by Online Security

security_churn_rate = (
    data.groupby("OnlineSecurity")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Online Security:")
print(security_churn_rate.round(2))

# Churn Analysis by Paperless Billing

paperless_churn = pd.crosstab(
    data["PaperlessBilling"],
    data["Churn"]
)
print("Churn Analysis by Paperless Billing:")
print(paperless_churn)

# Churn Rate by Paperless Billing

paperless_churn_rate = (
    data.groupby("PaperlessBilling")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("Churn Rate by Paperless Billing:")
print(paperless_churn_rate.round(2))

# Churn Analysis by Partner

partner_churn = pd.crosstab(
    data["Partner"],
    data["Churn"]
)
print("Churn Analysis by Partner:")
print(partner_churn)

# Churn Analysis by Dependents

dependents_churn = pd.crosstab(
    data["Dependents"],
    data["Churn"]
)
print("Churn Analysis by Dependents:")
print(dependents_churn)

# Average Monthly Charges by Contract

contract_monthly_charges = (
    data.groupby("Contract")["MonthlyCharges"].mean()
)
print("Average Monthly Charges by Contract:")
print(contract_monthly_charges.round(2))

# Total Revenue Analysis

total_revenue = data["TotalCharges"].sum()
print("Total Revenue:", round(total_revenue, 2))

# Revenue by Churn Status

revenue_by_churn = data.groupby("Churn")["TotalCharges"].sum()
print("Revenue by Churn Status:")
print(revenue_by_churn.round(2))

# Monthly Charges by Churn Status

monthly_revenue_churn = (
    data.groupby("Churn")["MonthlyCharges"].sum()
)
print("Monthly Charges by Churn Status:")
print(monthly_revenue_churn.round(2))

# High-Risk Customer Identification

high_risk_customers = data[data["Churn"] == "Yes"]

print("High-Risk Customers:")
print(high_risk_customers.head())
print("Total High-Risk Customers:", len(high_risk_customers))

# Customer Retention Rate

retention_rate = (active_customers / total_customers) * 100
print("Customer Retention Rate:", round(retention_rate, 2), "%")

# Final Project KPI Summary

print("\nCUSTOMER CHURN ANALYSIS SUMMARY")
print("--------------------------------")

print("Total Customers:", total_customers)
print("Active Customers:", active_customers)
print("Churned Customers:", churned_customers)

print("Churn Rate:", round(churn_rate, 2), "%")
print("Retention Rate:", round(retention_rate, 2), "%")

print("Average Monthly Charges:",
      round(data["MonthlyCharges"].mean(), 2))

print("Average Total Charges:",
      round(data["TotalCharges"].mean(), 2))

print("Average Customer Tenure:",
      round(data["tenure"].mean(), 2), "Months")

# Export Cleaned Dataset

data.to_csv("cleaned_customer_churn.csv", index=False)
print("Cleaned dataset exported successfully!")
