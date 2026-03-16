import pandas as pd

def clean_data(data):
	
	## Dataframe information for columns, null values and datatypes

	print('Dataset information:',data.info())

	## using describe for getting Statistical summary of each columns for count , mean , std dev, etc

	default_rate = data['SeriousDlqin2yrs'].mean()

	print("Default Rate:", round(default_rate*100,2), "%")

	# Check dataset size

	print("Dataset Shape:", data.shape)

	# clearing unwanted columns

	data.drop(columns = ['Unnamed: 0'] ,inplace = True) 

	# Target varaiable of our model is SeriousDlqin2yrs 
	## Lets count all defaults values of 0 and 1 

	data['SeriousDlqin2yrs'].value_counts(normalize = True)

	## checking for counting missing values 

	missing_table = pd.DataFrame({"Missing Values": data.isnull().sum(),"Percentage": (data.isnull().sum()/len(data))*100})

	## Now we can see both monthly income and number of dependants are having null values , we can handle this two methods either by using pandas or using
	## scikit learn ... 

	from sklearn.impute import SimpleImputer
	imputer_median = SimpleImputer(strategy = 'median')
	## Drop the temprary column debt ratio group

	data[['MonthlyIncome','NumberOfDependents']] = imputer_median.fit_transform(data[['MonthlyIncome','NumberOfDependents']]).astype(float)
	
	data.info()
	
	##Now check again for any other missing values 

	missing_data = data.isnull()
	for column in data:
    		print(column)
    		print(missing_data[column].value_counts())
    		print(" ")

    return data