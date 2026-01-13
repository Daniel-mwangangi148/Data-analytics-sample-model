import pandas as pd
df = pd.read_csv("Student_Mental_Health_Academic_Pressure_2025.csv - Form Responses 1.csv")

df.head() #displays the first five row to understand colulm names, data foremat and sample values.
df.shape # Rows represent individual student responses and Columns represent survey variables
df.info() # Confirms data types, Checks for missing values, Helps identify potential cleaning needs
df.isnull().sum() # A value of 0 indicates no missing data in a column. Missing values would require cleaning or imputation
df.duplicated().sum() # 0 means no duplicate rows, Any value greater than 0 would indicate duplicated responses

print(df.head())
print(df.shape)
print(df.info())
print(df.duplicated().sum())

df.columns = df.columns.str.strip()
df = df.rename(columns={
    'How much academic pressure do you feel?': 'Academic Pressure',
    'How often do you feel stressed due to studies?': 'Stress Frequency',
    'How many hours do you sleep on average per night?': 'Sleep Duration',
    'What is the main cause of your academic stress?': 'Stress Cause',
    'Current Education Level': 'Education Level'
})

df.describe() # Descriptive Statistics
df.describe(include="object") # Frequency Counts
df['Gender'].value_counts() # Gender Distribution
#df['Stress Frequency'].value_counts() # Mental Health Status
df['Stress Frequency'].value_counts() # Stress Frequency
df['Sleep Duration'].value_counts() # Sleep Duration
df.groupby('Stress Frequency')['Academic Pressure'].mean() # Academic Pressure by Mental Health Status

#Visualization

import matplotlib.pyplot as plt

# Create a figure with 4 subplots
fig, axs = plt.subplots(2, 2, figsize=(12, 10))  # 2 rows, 2 columns

# Gender Distribution
df['Gender'].value_counts().plot(kind='bar', ax=axs[0, 0])
axs[0, 0].set_title('Gender Distribution of Students')
axs[0, 0].set_xlabel('Gender')
axs[0, 0].set_ylabel('Number of Students')

# Stress Frequency Distribution
df['Stress Frequency'].value_counts().plot(kind='bar', ax=axs[0, 1])
axs[0, 1].set_title('Frequency of Stress Due to Studies')
axs[0, 1].set_xlabel('Stress Frequency')
axs[0, 1].set_ylabel('Number of Students')

# Sleep Hours Distribution
df['Sleep Duration'].value_counts().plot(kind='bar', ax=axs[1, 0])
axs[1, 0].set_title('Average Sleep Hours per Night')
axs[1, 0].set_xlabel('Sleep Duration')
axs[1, 0].set_ylabel('Number of Students')

# Academic Pressure by Stress Frequency
df.groupby('Stress Frequency')['Academic Pressure'].mean().plot(kind='bar', ax=axs[1, 1])
axs[1, 1].set_title('Average Academic Pressure by Stress Frequency')
axs[1, 1].set_xlabel('Stress Frequency')
axs[1, 1].set_ylabel('Average Academic Pressure')

# Adjust layout and show all plots
plt.tight_layout()
plt.show()

#Code Implementation
# Comparative analysis: Academic Pressure by Stress Frequency
stress_pressure_mean = df.groupby('Stress Frequency')['Academic Pressure'].mean()

print("Average Academic Pressure by Stress Frequency:")
print(stress_pressure_mean)
