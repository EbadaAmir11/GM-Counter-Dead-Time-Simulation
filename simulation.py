

import numpy as np


# ============================================================
# BLOCK 1: APPLY NON-PARALYZABLE DEAD TIME
# ============================================================

def apply_dead_time(event_times, dead_time_seconds):
    """
    Apply a non-paralyzable dead-time model.

    An event is accepted if enough time has passed since
    the last accepted event. Otherwise, it is rejected.

    Dead time must be in seconds.

    Returns accepted and rejected events.
    """

    accepted_events = []
    rejected_events = []

    last_counted_time = -float("inf")

    for event_time in event_times:

        if event_time - last_counted_time >= dead_time_seconds:

            accepted_events.append(event_time)

            last_counted_time = event_time

        else:

            rejected_events.append(event_time)

    return accepted_events, rejected_events


# ============================================================
# BLOCK 2: DEAD-TIME RATE CORRECTION
# ============================================================

def correct_dead_time_rate(observed_rate, dead_time_seconds):

    if observed_rate < 0:

        raise ValueError("Observed rate cannot be negative.")

    if dead_time_seconds < 0:

        raise ValueError("Dead time cannot be negative.")

    if observed_rate * dead_time_seconds >= 1:

        raise ValueError(
            "Dead-time correction is not valid for this rate."
        )

    true_rate = observed_rate / (
        1 - observed_rate * dead_time_seconds
    )

    return true_rate


# ============================================================
# BLOCK 3: SIMULATION STATISTICS
# ============================================================

def calculate_simulation_statistics(counts):

    mean_value = np.mean(counts)

    variance_value = np.var(counts, ddof=1)

    std_value = np.std(counts, ddof=1)

    return mean_value, variance_value, std_value


# ============================================================
# BLOCK 4: GENERATE RANDOM EVENT ARRIVAL TIMES
# ============================================================

def generate_events(rate, total_time):

    event_times = []

    current_time = 0.0

    if rate < 0:

        raise ValueError("Event rate cannot be negative.")

    if rate == 0:

        return event_times

    while current_time < total_time:

        time_difference = np.random.exponential(1 / rate)

        current_time += time_difference

        if current_time < total_time:

            event_times.append(current_time)

    return event_times


# ============================================================
# BLOCK 5: EVENT-DRIVEN COUNTER SIMULATION
# ============================================================

def simulate_counter(
    source_rate,
    background_rate,
    total_time,
    dead_time_seconds,
    counting_interval
):

    # Generate source events
    source_times = generate_events(source_rate, total_time)

    # Generate background events
    background_times = generate_events(background_rate, total_time)

    # Combine and sort all incoming events
    all_events = source_times + background_times

    all_events.sort()

    # Apply non-paralyzable dead time
    accepted_events, rejected_events = apply_dead_time(
        all_events,
        dead_time_seconds
    )

    # Count accepted events in time intervals
    time_windows = np.arange(
        0,
        total_time + counting_interval,
        counting_interval
    )

    counts_per_window, bin_edges = np.histogram(
        accepted_events,
        bins=time_windows
    )

    # Calculate simulation statistics
    sim_mean, sim_variance, sim_std = (
        calculate_simulation_statistics(counts_per_window)
    )

    return {

        "source_events": source_times,

        "background_events": background_times,

        "all_events": all_events,

        "accepted_events": accepted_events,

        "rejected_events": rejected_events,

        "counts_per_window": counts_per_window,

        "mean": sim_mean,

        "variance": sim_variance,

        "std": sim_std
    }


# ============================================================
# PHASE 2: DEAD-TIME INVESTIGATION
# ============================================================

def run_dead_time_study(
    source_rate,
    background_rate,
    total_time,
    dead_times_microseconds
):

    # Generate incoming events ONCE
    source_events = generate_events(source_rate, total_time)

    background_events = generate_events(background_rate, total_time)

    # Combine source and background events
    all_events = source_events + background_events

    all_events.sort()

    # Count total incident events
    incident_count = len(all_events)

    results = []

    # Test each user-entered dead-time value
    for dead_time_microseconds in dead_times_microseconds:

        # Convert microseconds to seconds
        dead_time_seconds = dead_time_microseconds * 1e-6

        # Apply dead-time filtering
        accepted_events, rejected_events = apply_dead_time(
            all_events,
            dead_time_seconds
        )

        accepted_count = len(accepted_events)

        rejected_count = len(rejected_events)

        # Calculate recorded count rate
        observed_rate = accepted_count / total_time
      
        # Total incident rate used as the theoretical input
        incident_rate = source_rate + background_rate

        # Theoretical recorded rate for a non-paralyzable detector
        theoretical_rate = incident_rate / (
        1 + incident_rate * dead_time_seconds
        )

        # Calculate percentage of rejected events
        if incident_count > 0:

            rejected_percent = (
                rejected_count / incident_count
            ) * 100

        else:

            rejected_percent = 0

        # Store results
        results.append({

            "dead_time_microseconds": dead_time_microseconds,

            "incident_count": incident_count,

            "accepted_count": accepted_count,

            "rejected_count": rejected_count,

            "observed_rate": observed_rate,

            "rejected_percent": rejected_percent,

            "theoretical_rate": theoretical_rate

        })

    return results
