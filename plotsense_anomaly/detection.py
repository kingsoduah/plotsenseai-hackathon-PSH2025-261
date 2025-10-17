# # plotsense_anomaly/detection.py

# import pandas as pd
# import numpy as np

# def zscore_anomaly_detection(data: pd.Series, threshold: float = 1.5):
#     """
#     Detect anomalies in a numeric Pandas Series using Z-score.
    
#     Parameters:
#         data (pd.Series): Numeric column to check.
#         threshold (float): Z-score threshold. Default = 3.
    
#     Returns:
#         pd.DataFrame: Data with an "anomaly" column (True/False).
#     """
#     mean = data.mean()
#     std = data.std()

#     z_scores = (data - mean) / std
#     anomalies = np.abs(z_scores) > threshold

#     result = pd.DataFrame({
#         "value": data,
#         "zscore": z_scores,
#         "anomaly": anomalies
#     })

#     return result


import pandas as pd
import numpy as np

def zscore_anomaly_detection(data, threshold=1.5):
    """
    Detect anomalies in a numeric dataset using Z-score.
    
    Parameters:
        data (list or pd.Series): Input numeric data.
        threshold (float): Z-score cutoff for anomalies (default=2.0).
    
    Returns:
        pd.DataFrame with columns [value, zscore, anomaly]
    """
    df = pd.DataFrame({"value": data})
    mean = df["value"].mean()
    std = df["value"].std()
    
    df["zscore"] = (df["value"] - mean) / std
    df["anomaly"] = np.abs(df["zscore"]) > threshold
    return df
