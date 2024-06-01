import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib

# Load the dataset
df = pd.read_csv('data/recs2015_public_v4.csv')
df = df.dropna()

# List of energy types to predict
energy_types = ['KWH', 'NGXBTU', 'FOXBTU', 'LPXBTU']

def train_and_save_model(target_variable):
    features = df.drop(columns=['DOEID'] + energy_types)
    target = df[target_variable]
    
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)
    
    # Identify categorical and numerical columns
    categorical_cols = [col for col in features.columns if df[col].dtype == "object"]
    numerical_cols = [col for col in features.columns if df[col].dtype in ['int64', 'float64']]
    
    # Handle missing values using SimpleImputer
    numerical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    # Preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ])

    # Define the model
    model = RandomForestRegressor(n_estimators=100, random_state=42)

    # Create the pipeline
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('model', model)
                         ])

    # Train the model
    clf.fit(X_train, y_train)

    # Make predictions
    y_pred = clf.predict(X_test)

    # Evaluate the model
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred, squared=False)
    
    print(f"Results for {target_variable}: MAE={mae}, MSE={mse}, RMSE={rmse}")
    
    # Save the model
    joblib.dump(clf, f'models/{target_variable}_model.pkl')

# Train and save models for each energy type
for energy_type in energy_types:
    train_and_save_model(energy_type)
