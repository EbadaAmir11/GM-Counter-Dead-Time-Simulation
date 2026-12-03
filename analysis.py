
import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# EXPERIMENTAL CO-60 FREQUENCY DISTRIBUTION
# ============================================================
# ============================================================
# EXPERIMENTAL COUNTS VS TIME
# ============================================================

def plot_experimental_counts(experimental_cobalt_counts):

    plt.figure(figsize=(12, 5))

    plt.plot(
        np.arange(len(experimental_cobalt_counts)),
        experimental_cobalt_counts,
        marker="o",
        markersize=3
    )

    plt.xlabel("Time (seconds)")
    plt.ylabel("Counts per second")
    plt.title("Experimental Co-60 Counts vs Time")

    plt.grid(True)
    plt.tight_layout()
    plt.show()

# ============================================================
# BLOCK 12: STATISTICAL COMPARISON
# ============================================================

def print_statistical_comparison(
    co_mean,
    co_variance,
    co_std,
    co_simulated_mean,
    co_simulated_variance,
    co_simulated_std
):

    co_theoretical_mean = co_mean
    co_theoretical_variance = co_mean
    co_theoretical_std = np.sqrt(co_mean)

    print("\n========== CO-60 STATISTICAL COMPARISON ==========")

    print(
        f"{'Parameter':<22}"
        f"{'Theory':>12}"
        f"{'Experiment':>14}"
        f"{'Simulation':>14}"
    )

    print("-" * 62)

    print(
        f"{'Mean':<22}"
        f"{co_theoretical_mean:>12.3f}"
        f"{co_mean:>14.3f}"
        f"{co_simulated_mean:>14.3f}"
    )

    print(
        f"{'Variance':<22}"
        f"{co_theoretical_variance:>12.3f}"
        f"{co_variance:>14.3f}"
        f"{co_simulated_variance:>14.3f}"
    )

    print(
        f"{'Std. Deviation':<22}"
        f"{co_theoretical_std:>12.3f}"
        f"{co_std:>14.3f}"
        f"{co_simulated_std:>14.3f}"
    )


# ============================================================
# BLOCK 13: SIMULATED COUNTS VS TIME
# ============================================================

def plot_simulated_counts(co_simulated_counts):

    plt.figure(figsize=(12, 5))

    plt.plot(
        np.arange(len(co_simulated_counts)),
        co_simulated_counts
    )

    plt.xlabel("Time (seconds)")
    plt.ylabel("Counts per second")
    plt.title("Co-60 Simulated Counts vs Time")

    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ============================================================
# BLOCK 14: EXPERIMENTAL AND SIMULATED FREQUENCIES
# ============================================================

def plot_experimental_vs_simulated(
    co_distribution,
    co_simulated_counts
): 
    simulated_values, simulated_frequency = np.unique(
        co_simulated_counts,
        return_counts=True
    )

    # Plot both distributions
    plt.figure(figsize=(10, 6))

    plt.plot(
        co_distribution["N"],
        co_distribution["Frequency"],
        marker="o",
        label="Experimental Co-60"
    )

    plt.plot(
        simulated_values,
        simulated_frequency,
        marker="s",
        label="Simulated Co-60"
    )

    plt.xlabel("Counts per 1-second interval")
    plt.ylabel("Frequency")
    plt.title("Experimental vs Simulated Co-60 Frequency Distribution")

    plt.legend()
    plt.grid(True)
    plt.show()

    
# ============================================================
# BLOCK 15 AND 16: EXPERIMENTAL VS THEORETICAL
# ============================================================

def plot_experimental_theory(
    co_distribution,
    co_exp_theory
):

    plt.figure(figsize=(12, 6))

    plt.plot(
        co_distribution["N"],
        co_distribution["Frequency"],
        marker="o",
        label="Experimental Co-60"
    )

    plt.plot(
        co_exp_theory["count_values"],
        co_exp_theory["poisson_frequencies"],
        marker="x",
        label="Theoretical Poisson"
    )

    plt.plot(
        co_exp_theory["count_values"],
        co_exp_theory["gaussian_frequencies"],
        marker="^",
        linestyle="--",
        label="Theoretical Gaussian approximation"
    )

    plt.xlabel("Counts in one second")
    plt.ylabel("Frequency")

    plt.title("Experimental Co-60 vs Theoretical Distributions")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ============================================================
# BLOCK 17 AND 18: SIMULATED VS THEORETICAL
# ============================================================

def plot_simulated_theory(
    co_simulated_counts,
    co_sim_theory
):

    co_sim_max = int(
        max(
            np.max(co_simulated_counts),
            np.max(co_sim_theory["count_values"])
        )
    )

    plt.figure(figsize=(12, 6))

    plt.hist(
        co_simulated_counts,
        bins=np.arange(
            -0.5,
            co_sim_max + 1.5,
            1
        ),
        edgecolor="black",
        alpha=0.35,
        label="Simulated Co-60"
    )

    plt.plot(
        co_sim_theory["count_values"],
        co_sim_theory["poisson_frequencies"],
        marker="x",
        label="Theoretical Poisson"
    )

    plt.plot(
        co_sim_theory["count_values"],
        co_sim_theory["gaussian_frequencies"],
        marker="^",
        linestyle="--",
        label="Theoretical Gaussian approximation"
    )

    plt.xlabel("Counts in one second")
    plt.ylabel("Frequency")

    plt.title("Simulated Co-60 vs Theoretical Distributions")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ============================================================
# COMBINED GRAPH: EXPERIMENTAL, SIMULATED AND THEORETICAL
# ============================================================

def plot_combined_distribution(
    experimental_cobalt_counts,
    co_simulated_counts,
    co_exp_theory,
    co_sim_theory
):

    max_count = int(
        max(
            np.max(experimental_cobalt_counts),
            np.max(co_simulated_counts),
            np.max(co_exp_theory["count_values"]),
            np.max(co_sim_theory["count_values"])
        )
    )

    bins = np.arange(
        -0.5,
        max_count + 1.5,
        1
    )

    plt.figure(figsize=(12, 7))

    # Experimental histogram

    plt.hist(
        experimental_cobalt_counts,
        bins=bins,
        histtype="step",
        linewidth=2,
        label="Experimental Co-60"
    )

    # Simulated histogram

    plt.hist(
        co_simulated_counts,
        bins=bins,
        histtype="step",
        linewidth=2,
        label="Simulated Co-60"
    )

    # Experimental theoretical curves

    plt.plot(
        co_exp_theory["count_values"],
        co_exp_theory["poisson_frequencies"],
        marker="o",
        label="Experimental Mean - Poisson"
    )

    plt.plot(
        co_exp_theory["count_values"],
        co_exp_theory["gaussian_frequencies"],
        marker=".",
        label="Experimental Mean - Gaussian"
    )

    # Simulated theoretical curves

    plt.plot(
        co_sim_theory["count_values"],
        co_sim_theory["poisson_frequencies"],
        marker="s",
        label="Simulated Mean - Poisson"
    )

    plt.plot(
        co_sim_theory["count_values"],
        co_sim_theory["gaussian_frequencies"],
        marker="x",
        label="Simulated Mean - Gaussian"
    )

    plt.xlabel("Counts per second")
    plt.ylabel("Frequency")

    plt.title(
        "Experimental and Simulated Co-60 Counting Distributions"
    )

    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()



# ============================================================
# FINAL RESULTS SUMMARY
# ============================================================

def print_final_summary(
    co_mean,
    co_simulated_mean,
    co_std,
    co_simulated_std,
    co_variance,
    co_simulated_variance
):

    print("\n--- MEAN COMPARISON ---")

    print("Experimental Co-60 mean:", co_mean)
    print("Simulated Co-60 mean:", co_simulated_mean)

    print(
        "Difference:",
        abs(co_mean - co_simulated_mean)
    )

    print("\n--- STANDARD DEVIATION ---")

    print("Experimental standard deviation:", co_std)
    print("Simulated standard deviation:", co_simulated_std)

    print("\n--- VARIANCE ---")

    print("Experimental variance:", co_variance)
    print("Simulated variance:", co_simulated_variance)


# ============================================================
# PHASE 2: DEAD TIME VS RECORDED COUNT RATE
# ============================================================

def plot_dead_time_microseconds_vs_rate(results):

    dead_times = [
        result["dead_time_microseconds"] for result in results
    ]

    recorded_rates = [
        result["observed_rate"] for result in results
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        dead_times,
        recorded_rates,
        marker="o"
    )

    plt.xlabel("Dead Time (microseconds)")
    plt.ylabel("Recorded Count Rate (counts/second)")

    plt.title("Effect of Dead Time on Recorded Count Rate")

    plt.grid(True)
    plt.tight_layout()
    plt.show()


# ============================================================
# PHASE 2: DEAD TIME VS PERCENTAGE OF LOST EVENTS
# ============================================================

def plot_dead_time_microseconds_vs_event_loss(results):

    dead_times = [
        result["dead_time_microseconds"] for result in results
    ]

    lost_percentages = [
        result["rejected_percent"] for result in results
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        dead_times,
        lost_percentages,
        marker="s"
    )

    plt.xlabel("Dead Time (microseconds)")
    plt.ylabel("Events Lost (%)")

    plt.title("Effect of Dead Time on Event Loss")

    plt.grid(True)
    plt.tight_layout()
    plt.show()

def plot_dead_time_simulated_vs_theoretical(results):

    dead_times = [
        result["dead_time_microseconds"]
        for result in results
    ]

    simulated_rates = [
        result["observed_rate"]
        for result in results
    ]

    theoretical_rates = [
        result["theoretical_rate"]
        for result in results
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        dead_times,
        simulated_rates,
        marker="o",
        label="Simulated"
    )

    plt.plot(
        dead_times,
        theoretical_rates,
        marker="s",
        linestyle="--",
        label="Theoretical"
    )

    plt.xlabel("Detector Dead Time (microseconds)")
    plt.ylabel("Recorded Count Rate (counts/s)")
    plt.title("Simulated vs Theoretical Recorded Count Rate")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()