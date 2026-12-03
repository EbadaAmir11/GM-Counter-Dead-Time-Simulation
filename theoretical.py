
# theoretical.py

import numpy as np
from scipy.stats import poisson, norm


def calculate_distributions(mean_value, number_of_readings, observed_counts):

    max_count = max(
        int(np.max(observed_counts)),
        int(np.ceil(mean_value + 5 * np.sqrt(mean_value)))
    )

    count_values = np.arange(0, max_count + 1)

    # Poisson probabilities

    poisson_probabilities = poisson.pmf(
        count_values,
        mean_value
    )

    # Gaussian approximation using Poisson mean and standard deviation

    gaussian_probabilities = (

        norm.cdf(
            count_values + 0.5,
            loc=mean_value,
            scale=np.sqrt(mean_value)
        )

        -

        norm.cdf(
            count_values - 0.5,
            loc=mean_value,
            scale=np.sqrt(mean_value)
        )
    )

    # Convert probabilities into expected frequencies

    poisson_frequencies = (
        poisson_probabilities * number_of_readings
    )

    gaussian_frequencies = (
        gaussian_probabilities * number_of_readings
    )

    return {

        "count_values": count_values,

        "poisson_frequencies": poisson_frequencies,

        "gaussian_frequencies": gaussian_frequencies
    }
