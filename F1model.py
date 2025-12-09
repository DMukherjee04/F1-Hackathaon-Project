from sklearn.model_selection import RandomizedSearchCV, TimeSeriesSplit
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from xgboost import XGBRegressor
import numpy as np
import pandas as pd

df=pd.read_csv('train.csv') 
# the train.csv is updated manually. initially it had data till 2024.
# after predicting for 1st race of 2025, the first races data was added to the train.csv.
# and prediction was done for 2025, 2nd race.
# and so on.
df_next = pd.read_csv('Race20.csv')
id_df=pd.read_csv('verify.csv')
df_next_final = df_next.drop(columns=['Position'])

X = df.drop(columns=['Position'])  
y = df['Position']                 
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

model = XGBRegressor(
    objective="reg:squarederror",
    eval_metric="rmse",
    random_state=42
)

param_dist = {
    "n_estimators": np.arange(300, 900, 100),       # 300–800
    "max_depth": np.arange(3, 10),                  # 3–9
    "learning_rate": [0.01, 0.03, 0.05, 0.1],       
    "subsample": [0.7, 0.8, 0.9, 1.0],              # row sampling
    "colsample_bytree": [0.7, 0.8, 0.9, 1.0],       # feature sampling
    "min_child_weight": [1, 3, 5, 7],
    "gamma": [0, 0.1, 0.2, 0.3]                     # regularization
}

tscv = TimeSeriesSplit(n_splits=5)

rs = RandomizedSearchCV(
    estimator=model,
    param_distributions=param_dist,
    n_iter=40,                                  # 40 random combinations
    scoring="neg_root_mean_squared_error",
    cv=tscv,
    n_jobs=-1,
    verbose=2,
    random_state=42
)

rs.fit(X_train, y_train)

print("Best Params:", rs.best_params_)
print("Best CV RMSE:", -rs.best_score_)

best_model = rs.best_estimator_
best_model.fit(X_train, y_train)

y_pred = best_model.predict(X_test)
test_rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print("Test RMSE:", test_rmse)

predictions = best_model.predict(df_next_final)
f_next=pd.DataFrame({
    "raw_position":predictions
})
f_next['ID']=id_df.loc[2515:2534,"DriverID"].values
f_next['position']=f_next["raw_position"].rank(method="first").astype(int)

f_next_drop=f_next.drop(columns=['raw_position'])
f_next_final=f_next_drop.sort_values("position").reset_index(drop=True)
f_next_final.to_csv('Race20Op.csv',index=False)



