def build_features(df):
    x=df.copy()
    x["dependency_pressure"]=x["risk"]*x["failure"]
    x["combined_risk"]=x["risk"]+x["dependency_pressure"]
    return x
