import shap

def shap_explain(model, X):

    explainer = shap.TreeExplainer(model)
    shap_values = explainer(X)
    shap.summary_plot(shap_values[:,:,1], X)

    return shap_values