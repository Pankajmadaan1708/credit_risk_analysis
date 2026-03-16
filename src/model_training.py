from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

def train_rf_model(data):

    X = data.drop("SeriousDlqin2yrs", axis=1)
    y = data["SeriousDlqin2yrs"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42 )

    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    model = RandomForestClassifier(random_state=42)

    model.fit(X_train, y_train)

    return model, X_test, y_test

def train_lr_model(data):
	
	
    X = data.drop("SeriousDlqin2yrs", axis=1)
    y = data["SeriousDlqin2yrs"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42 )

    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    regr= LogisticRegression(max_iter = 1000)
    regr.fit(X_train,y_train)

    return regr, X_test, y_test