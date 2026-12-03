
# main.py

import numpy as np
import os

print("Current working directory:")
print(os.getcwd())

print("Files in this directory:")
print(os.listdir())


from experimental import load_experimental_data

from simulation import (
    correct_dead_time_rate,
    simulate_counter,
    run_dead_time_study
)

from theoretical import calculate_distributions

from analysis import (
    print_statistical_comparison,
    plot_experimental_counts,
    plot_simulated_counts,
    plot_experimental_vs_simulated,
    plot_experimental_theory,
    plot_simulated_theory,
    plot_combined_distribution,
    plot_dead_time_microseconds_vs_rate,
    plot_dead_time_microseconds_vs_event_loss,
    plot_dead_time_simulated_vs_theoretical
)


# ============================================================
# BLOCK 1: PROJECT SETTINGS
# ============================================================

CO_FILE = "exp cobalt.xlsx"

BACKGROUND_FILE = "exp (bgr).xlsx"

CO_MEASUREMENT_TIME = 1

BACKGROUND_MEASUREMENT_TIME = 5

counting_interval = 1

def get_dead_time(allow_done=False):

    while True:

        user_input = input("Enter detector dead time (microseconds): ")

        if allow_done and user_input.lower() == "done":

            return None

        try:

            dead_time_microseconds = float(user_input)

            if dead_time_microseconds < 0:

                print("Dead time cannot be negative.")

                continue

            # Convert microseconds into seconds
            dead_time_seconds = dead_time_microseconds * 1e-6

            print(
                "Dead time:",
                f"{dead_time_seconds:.6f}",
                "seconds"
            )

            return dead_time_microseconds, dead_time_seconds

        except ValueError:

            print("Please enter a valid number.")

# Get reference dead time for Phase 1

dead_time_microseconds, dead_time_seconds = get_dead_time()

print("\nSelected detector dead time:")
print("Microseconds:", dead_time_microseconds)
print("Seconds:", dead_time_seconds)



# ============================================================
# BLOCK 2: LOAD EXPERIMENTAL DATA
# ============================================================

cobalt = load_experimental_data(
    CO_FILE,
    load_distribution=True
)

background = load_experimental_data(
    BACKGROUND_FILE,
    load_distribution=False
)


experimental_cobalt_counts = cobalt["counts"]

experimental_background_counts = background["counts"]


co_mean = cobalt["mean"]

co_variance = cobalt["variance"]

co_std = cobalt["std"]


background_mean = background["mean"]

background_variance = background["variance"]

background_std = background["std"]


co_distribution = cobalt["distribution"]


# ============================================================
# BLOCK 3: BACKGROUND RATE
# ============================================================

# Background mean has already been divided by 5 in Excel.

background_rate = background_mean


# ============================================================
# BLOCK 4: EXPERIMENTAL STATISTICS
# ============================================================

print("\n========== EXPERIMENTAL STATISTICS ==========")

print("\nCO-60")

print("Number of readings:", len(experimental_cobalt_counts))

print("Mean:", co_mean)

print("Variance:", co_variance)

print("Standard deviation:", co_std)


print("\nBACKGROUND")

print("Number of readings:", len(experimental_background_counts))

print("Mean per second:", background_mean)

print("Background rate:", background_rate)


# ============================================================
# BLOCK 5: INCIDENT RATE ESTIMATION
# ============================================================

co_total_incident_rate = correct_dead_time_rate(
    co_mean,
    dead_time_seconds=dead_time_seconds
)

background_incident_rate = correct_dead_time_rate(
    background_rate,
    dead_time_seconds=dead_time_seconds
)

co_source_rate = (
    co_total_incident_rate - background_incident_rate
)

if co_source_rate <= 0:

    raise ValueError(
        "Estimated Co-60 source rate must be positive."
    )

# ============================================================
# BLOCK 6: SIMULATION SETTINGS
# ============================================================

co_total_time = (
    len(experimental_cobalt_counts)
    * CO_MEASUREMENT_TIME
)


print("\n========== CO-60 SIMULATION SETTINGS ==========")

print("Simulation duration:", co_total_time)

print("Source incident rate:", co_source_rate)

print("Background incident rate:", background_incident_rate)

print("Dead time:", f"{dead_time_seconds:.6f}", "seconds")


# ============================================================
# BLOCK 7: RUN SIMULATION
# ============================================================

co_simulation = simulate_counter(

    source_rate=co_source_rate,

    background_rate=background_incident_rate,

    total_time=co_total_time,

    dead_time_seconds=dead_time_seconds,

    counting_interval=counting_interval
)

# Extract simulation results

co_simulated_counts = co_simulation["counts_per_window"]

co_simulated_mean = co_simulation["mean"]

co_simulated_variance = co_simulation["variance"]

co_simulated_std = co_simulation["std"]


# ============================================================
# BLOCK 8: THEORETICAL DISTRIBUTIONS
# ============================================================

experimental_theory = calculate_distributions(
    co_mean,
    len(experimental_cobalt_counts),
    experimental_cobalt_counts
)


simulated_theory = calculate_distributions(
    co_simulated_mean,
    len(co_simulated_counts),
    co_simulated_counts
)


# ============================================================
# BLOCK 9: STATISTICAL COMPARISON
# ============================================================

print_statistical_comparison(

    co_mean,

    co_variance,

    co_std,

    co_simulated_mean,

    co_simulated_variance,

    co_simulated_std
)


# ============================================================
# BLOCK 10: PHASE:1 GRAPHS
# ============================================================

plot_experimental_counts(
    experimental_cobalt_counts
)


plot_simulated_counts(
    co_simulated_counts
)


plot_experimental_vs_simulated(
    co_distribution,
    co_simulated_counts
)


plot_experimental_theory(
    co_distribution,
    experimental_theory
)


plot_simulated_theory
(
    co_simulated_counts,
    simulated_theory
)

plot_combined_distribution
(
    experimental_cobalt_counts,
    co_simulated_counts,
    experimental_theory,
    simulated_theory
)


# ============================================================
# PHASE 2: DEAD-TIME STUDY
# ============================================================

print("\n============================================")
print("       PHASE 2: DEAD-TIME INVESTIGATION")
print("============================================")

print("Enter different dead-time values.")
print("Type 'done' when finished.")

# Store user-entered dead-time values
test_dead_times_microseconds = []

while True:

    dead_time_input = get_dead_time(allow_done=True)

    if dead_time_input is None:
        break

    dead_time_microseconds, dead_time_seconds = dead_time_input

    test_dead_times_microseconds.append(
        dead_time_microseconds
    )


# Run the entire study using the same incoming events
if len(test_dead_times_microseconds) == 0:

    print("No dead-time values entered. Phase 2 skipped.")

    dead_time_results = []

else:

    dead_time_results = run_dead_time_study(

        source_rate=co_source_rate,

        background_rate=background_incident_rate,

        total_time=co_total_time,

        dead_times_microseconds=test_dead_times_microseconds

    )


# ============================================================
# DISPLAY PHASE 2 RESULTS TABLE
# ============================================================

if dead_time_results:

   print("\n========== DEAD-TIME RESULTS ==========")

print(
    f"{'Dead Time (us)':<17}"
    f"{'Incident':<12}"
    f"{'Accepted':<12}"
    f"{'Rejected':<12}"
    f"{'Simulated Rate':<18}"
    f"{'Theory Rate':<12}"
    f"{'Lost (%)':<15}"
)

print("-" * 98)

for result in dead_time_results:

    print(
        f"{result['dead_time_microseconds']:<17.1f}"
        f"{result['incident_count']:<12}"
        f"{result['accepted_count']:<12}"
        f"{result['rejected_count']:<12}"
        f"{result['observed_rate']:<18.3f}"
        f"{result['rejected_percent']:<12.2f}"
        f"{result['theoretical_rate']:<15.3f}"
    )

    
# ============================================================
# BLOCK : PHASE 2 GRAPHS
# ============================================================

# ============================================================
# PHASE 2: GRAPHS
# ============================================================

if dead_time_results:

    plot_dead_time_microseconds_vs_rate(
        dead_time_results
    )

    plot_dead_time_microseconds_vs_event_loss(
        dead_time_results
    )

    plot_dead_time_simulated_vs_theoretical
    (
        dead_time_results
    )
# ============================================================
# BLOCK 11: FINAL SUMMARY
# ============================================================

print("\n============================================")

print("          GM COUNTER PROJECT SUMMARY")

print("============================================")


print("\nEXPERIMENTAL CO-60")

print("Mean:", co_mean)

print("Variance:", co_variance)

print("Standard deviation:", co_std)


print("\nSIMULATED CO-60")

print("Mean:", co_simulated_mean)

print("Variance:", co_simulated_variance)

print("Standard deviation:", co_simulated_std)


print("\nTHEORETICAL EXPERIMENTAL DISTRIBUTIONS")

print("Poisson mean:", co_mean)

print("Poisson standard deviation:", np.sqrt(co_mean))


print("\nTHEORETICAL SIMULATED DISTRIBUTIONS")

print("Poisson mean:", co_simulated_mean)

print("Poisson standard deviation:", np.sqrt(co_simulated_mean))


print("\nBACKGROUND")

print("Measured background rate:", background_rate)

print("Corrected background incident rate:",
      background_incident_rate)


print("\nSimulation completed.")
