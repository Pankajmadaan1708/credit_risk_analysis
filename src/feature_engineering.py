def create_features_Random_forest(data):

	feature_importance = pd.Series(rf.feature_importances_,index=X.columns).sort_values(ascending=False)
	print(feature_importance)
    return data

def create_features_logistic_regression(data):
	
	coefficients = regr.coef_[0]
	log_feature_importance = pd.DataFrame
	({"Feature": X.columns , "Coefficient": coefficients}).sort_values(by="Coefficient", ascending=False)
	print(log_feature_importance)

   return data