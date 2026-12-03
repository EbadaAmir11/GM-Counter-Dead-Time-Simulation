# Event-Driven Simulation and Statistical Investigation of Dead-Time Effects in a Geiger–Müller Radiation Detector

## 1. Project Overview

This project presents a Python-based, event-driven simulation of a Geiger–Müller (GM) radiation detector using experimental Co-60 source and background radiation measurements.

The project investigates radioactive counting statistics and examines how detector dead time affects the number of registered events and the recorded count rate. Experimental measurements are compared with theoretical Poisson statistics and simulated results.

The simulation also implements a non-paralyzable dead-time model, allowing different dead-time values to be tested using the same generated event stream.

## 2. Motivation

I developed this project to strengthen my understanding of radiation detection through a practical computational application of Python.

Having previously worked with a Geiger–Müller counter, I was familiar with its operation and had access to experimental Co-60 and background radiation measurements. I became particularly interested in detector dead time and its influence on recorded counting rates.

Since a GM counter cannot register another event during its inactive period, I wanted to investigate how this limitation affects recorded counts and counting statistics. I therefore developed an event-driven simulation to study these effects under controlled conditions, allowing detector dead time to be varied while keeping the generated event stream constant.

## 3. Project Objectives

- Analyze experimental radiation-counting measurements.
- Compare experimental counting distributions with theoretical Poisson and Gaussian approximations.
- Develop an event-driven simulation using experimental source and background rates.
- Implement a non-paralyzable detector dead-time model.
- Investigate how varying dead time affects accepted events, rejected events, and recorded count rates.
- Compare simulated recorded rates with theoretical predictions.

## 4. Experimental Data

The simulation uses experimental measurements collected with a GM counter.

| Parameter | Co-60 source | Background |
|---|---:|---:|
| Number of readings | 750 | 150 |
| Measurement interval | 1 second | 5 seconds |
| Mean count rate | 11.943 counts/s | 0.309 counts/s |
| Variance | 11.488 | — |
| Standard deviation | 3.389 | — |

The Co-60 measurements were collected at an operating voltage of 850 V.

The source and background measurements were used to estimate their respective incident rates for the simulation.

## 5. Project Methodology

The project is divided into two phases.

### Phase 1: Experimental and Statistical Analysis

The first phase focuses on the statistical behaviour of radiation-counting measurements.

The following analyses were performed:

- Calculation of experimental mean, variance, and standard deviation.
- Comparison of experimental measurements with theoretical Poisson statistics.
- Examination of Gaussian approximations to the counting distributions.
- Generation of simulated radiation events using the estimated Co-60 source and background incident rates.
- Comparison of experimental and simulated counting statistics.

**Selected statistical comparison**

| Parameter | Theory | Experiment | Simulation |
|---|---:|---:|---:|
| Mean | 11.943 | 11.943 | 11.931 |
| Variance | 11.943 | 11.488 | 12.265 |
| Standard deviation | 3.456 | 3.389 | 3.502 |

The results show that the simulated counting statistics are reasonably close to the experimental measurements, with differences arising partly from statistical fluctuations.

**Phase 1 graphs:** [View experimental and statistical analysis graphs](Phase%201/)

### Phase 2: Investigation of Detector Dead Time

The second phase investigates how detector dead time affects the recorded radiation-counting rate.

A non-paralyzable dead-time model was implemented. In this model, after registering an event, the detector remains inactive for a specified period. Events arriving during this interval are rejected, but rejected events do not extend the inactive period.

The simulation allows the user to enter different dead-time values in microseconds.

To make the comparison controlled, the same generated event stream is reused for every tested dead-time value. This keeps the incident events constant while changing only the detector dead time.

For each value, the program calculates:

- Total incident events
- Accepted events
- Rejected events
- Simulated recorded count rate
- Theoretical recorded count rate
- Percentage of rejected events

#### Theoretical Model

The theoretical recorded rate for a non-paralyzable detector is:

\[
R_{\mathrm{recorded}} =
\frac{R_{\mathrm{incident}}}
{1+R_{\mathrm{incident}}\tau}
\]

Where:

- \(R_{\mathrm{recorded}}\) = theoretical recorded count rate
- \(R_{\mathrm{incident}}\) = incident event rate
- \(\tau\) = detector dead time in seconds

The incident rate used for the theoretical calculation is obtained from the generated event stream:

\[
R_{\mathrm{incident}} =
\frac{N_{\mathrm{incident}}}{T}
\]

Where \(N_{\mathrm{incident}}\) is the total number of generated events and \(T\) is the simulation duration.

#### Selected Simulation Results

The following results were obtained from a 750-second simulation with 9,080 incident events.

| Dead time (µs) | Incident | Accepted | Rejected | Simulated rate (counts/s) | Theory rate (counts/s) | Lost (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 9080 | 9080 | 0 | 12.107 | 12.107 | 0.00 |
| 50 | 9080 | 9077 | 3 | 12.103 | 12.099 | 0.03 |
| 100 | 9080 | 9069 | 11 | 12.092 | 12.092 | 0.12 |
| 150 | 9080 | 9063 | 17 | 12.084 | 12.085 | 0.19 |
| 200 | 9080 | 9055 | 25 | 12.073 | 12.077 | 0.28 |

The results demonstrate a gradual decrease in accepted events and recorded count rate as detector dead time increases. The simulated rates also follow the theoretical predictions closely.

**Phase 2 graphs:** [View dead-time investigation graphs](Phase%202/)

## 6. Technologies and Libraries

- **Python 3** – Simulation and data analysis
- **NumPy** – Numerical operations and random event generation
- **Pandas** – Experimental data handling
- **SciPy** –  (scipy.stats) – Theoretical Poisson and Gaussian       distribution calculations
- **Matplotlib** – Statistical plots and visualization

## 7. Project Structure

```text
GM-Counter-Dead-Time-Simulation/
│
├── main.py
├── experimental.py
├── simulation.py
├── theoretical.py
├── analysis.py
│
├── exp cobalt.xlsx
├── exp (bgr).xlsx
│
├── Phase 1/
│   └── Statistical analysis graphs
│
└── Phase 2/
    └── Dead-time investigation graphs
```

## 8. Running the Project

1. Install Python 3.
2. Install the required libraries:

```bash
pip install numpy pandas matplotlib scipy openpyxl
```

3. Download or clone this repository.
4. Keep the Excel files and Python modules in the same project directory.
5. Run the main program:

```bash
python main.py
```

6. Enter the desired detector dead time in microseconds when prompted.
7. For the Phase 2 investigation, enter multiple dead-time values and type `done` when finished.

## 9. Model Assumptions and Limitations

- The simulation uses a non-paralyzable dead-time model.
- The incident event stream is generated statistically using the estimated source and background rates.
- The same generated event stream is used for different dead-time values to enable controlled comparisons.
- The theoretical calculation assumes a constant incident rate and an ideal non-paralyzable detector.
- The simulation represents an idealized detector response and does not account for every physical characteristic of an actual GM counter.
- The investigated dead-time values are simulation inputs, not experimentally measured dead-time values of the physical detector.

## 10. Conclusion

This project combines experimental radiation-counting measurements, statistical analysis, and event-driven simulation to investigate the behaviour of a Geiger–Müller detector.

The first phase examines the relationship between experimental, theoretical, and simulated counting statistics. The second phase demonstrates how detector dead time influences event acceptance and recorded counting rates.

The comparison between simulated and theoretical results provides a computational investigation of non-paralyzable detector behaviour and reinforces the importance of dead-time effects in radiation measurements.

## Author

**Ebada Amir**  
BS Applied Physics – Electronics  
NED University of Engineering & Technology, Karachi

