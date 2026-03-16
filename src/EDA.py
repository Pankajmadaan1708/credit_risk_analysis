import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def DefaultVsNonDefault(data):
    
	data['SeriousDlqin2yrs'].value_counts().plot(kind='bar')
	plt.figure(figsize=(8,5))
	sns.countplot(x='SeriousDlqin2yrs', data=data)
	plt.title("Default vs Non Default Customers")
	plt.xlabel("Default Status (1 = Default)")
	plt.ylabel("Count")
	plt.show()

def plot_age_distribution(data):

    plt.figure(figsize=(8,5))
    sns.histplot(data['age'], bins=30, kde=True)
    plt.title("Age Distribution")
    plt.show()


def plot_correlation(data):

    plt.figure(figsize=(12,8))
    sns.heatmap(data.corr(), annot=True, cmap='coolwarm')
    plt.title("Feature Correlation Matrix")
    plt.show()

def Credit_Score_Distribution(data):

	plt.figure(figsize=(8,5))
	sns.histplot(data['RevolvingUtilizationOfUnsecuredLines'].clip(upper=1),bins = 50, kde=True)
	plt.title("Credit Score Distribution")
	plt.xlabel("Revolving Utilization")
	plt.ylabel("Frequency")
	plt.show()

def Monthly_income_distribution(data):

	log_income = np.log1p(data['MonthlyIncome'])
	plt.figure(figsize=(8,5))
	sns.histplot(log_income, bins=50, kde=True)
	plt.title("Monthly Income Distribution")
	plt.xlabel("Monthly Income")
	plt.show()

def Debt_Ratio_Distribution(data):

	debt_ratio = np.log1p(data['DebtRatio'])
	plt.figure(figsize=(8,5))
	sns.histplot(debt_ratio, bins=60, kde=True)
	plt.title("Debt ratio Distribution")
	plt.xlabel("Debt Ratio")
	plt.show()

def SeriousDlqin2yrs_vs_NumberOfTimes90DaysLate(data):

	plt.figure(figsize=(8,5))
	late_payment_analysis = (data.groupby('NumberOfTimes90DaysLate')['SeriousDlqin2yrs'].mean().reset_index())
	sns.lineplot(x='NumberOfTimes90DaysLate',y='SeriousDlqin2yrs',data=late_payment_analysis,marker='o')
	plt.title("Default Rate vs Number of 90-Day Late Payments")
	plt.xlabel("Number of Times 90 Days Late")
	plt.ylabel("Default Rate")
	plt.show()