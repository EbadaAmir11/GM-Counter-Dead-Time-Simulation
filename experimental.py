

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.stats import poisson, norm


# ============================================================
# BLOCK 1: EXPERIMENTAL FILE SETTINGS
# ============================================================

CO_FILE = "exp cobalt.xlsx"
BACKGROUND_FILE = "exp (bgr).xlsx"

HEADER_ROW = 1

CO_MEASUREMENT_TIME = 1
BACKGROUND_MEASUREMENT_TIME = 5

counting_interval = 1

# ============================================================
# BLOCK 3: LOAD EXCEL DATA
# ============================================================

def load_excel_data(file_name):

    data = pd.read_excel(file_name, header=HEADER_ROW)

    data.columns = data.columns.astype(str).str.strip()

    print("\nFile loaded:", file_name)
    print("Columns:", data.columns.tolist())

    return data



# ============================================================
# BLOCK 4: FIND EXCEL COLUMNS AND STATISTICS
# ============================================================

def find_column(data, possible_names):

    cleaned_names = {}

    for column in data.columns:

        name = str(column).lower()

        name = "".join(
            character for character in name
            if character.isalnum()
        )

        cleaned_names[name] = column

    for possible_name in possible_names:

        name = possible_name.lower()

        name = "".join(
            character for character in name
            if character.isalnum()
        )

        if name in cleaned_names:

            return cleaned_names[name]

    return None


def get_excel_statistic(data, possible_names):

    column = find_column(data, possible_names)

    if column is None:

        return None

    values = pd.to_numeric(
        data[column],
        errors="coerce"
    ).dropna()

    if len(values) == 0:

        return None

    return float(values.iloc[0])


def load_experimental_data(file_name, load_distribution=True):

    data = load_excel_data(file_name)

    # --------------------------------------------------------
    # EXPERIMENTAL COUNT READINGS
    # --------------------------------------------------------

    counts_column = find_column(data, ["Counts"])

    if counts_column is None:

        raise ValueError(
            "Counts column not found in " + file_name
        )

    counts = pd.to_numeric(
        data[counts_column],
        errors="coerce"
    ).dropna().to_numpy(dtype=float)


    # --------------------------------------------------------
    # IMPORT EXPERIMENTAL STATISTICS
    # --------------------------------------------------------

    mean_value = get_excel_statistic(
        data, ["Mean"]
    )

    variance_value = get_excel_statistic(
        data, ["Variance"]
    )

    std_value = get_excel_statistic(
        data, ["Standard Deviation", "Std"]
    )

    if mean_value is None:

        raise ValueError(
            "Mean not found in " + file_name
        )

    if variance_value is None:

        raise ValueError(
            "Variance not found in " + file_name
        )

    if std_value is None:

        raise ValueError(
            "Standard deviation not found in " + file_name
        )


    # --------------------------------------------------------
    # IMPORT EXPERIMENTAL FREQUENCY DISTRIBUTION
    # Only needed for Co-60.
    # --------------------------------------------------------

    distribution = None

    if load_distribution:

        n_column = find_column(data, ["N"])

        frequency_column = find_column(
            data, ["Frequency", "Freqency"]
        )

        if n_column is None or frequency_column is None:

            raise ValueError(
                "N or Frequency column not found in "
                + file_name
            )

        distribution = pd.DataFrame({

            "N": pd.to_numeric(
                data[n_column],
                errors="coerce"
            ),

            "Frequency": pd.to_numeric(
                data[frequency_column],
                errors="coerce"
            )

        }).dropna()

    return {

        "counts": counts,

        "mean": mean_value,

        "variance": variance_value,

        "std": std_value,

        "distribution": distribution
    }

