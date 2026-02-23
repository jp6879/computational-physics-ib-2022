# 2D Ising Model Simulation - Final Project

This directory contains the final project for the **Computational Physics** course: an extensive computational study of the 2D Ising Model. This project demonstrates phase transitions and critical phenomena in statistical mechanics.

## Implementation Details

The core simulation is written in **C++** for maximum performance. It implements the **Metropolis-Hastings Monte Carlo algorithm** to simulate the spin dynamics of a 2D ferromagnetic lattice. 

- **Language:** C++11 (Simulation), Python (Analysis)
- **Algorithm:** Metropolis-Hastings
- **Observables Tracked:** Energy per spin, Magnetization per spin, Specific Heat, Magnetic Susceptibility.

## Analysis and Results

All heavily simulated data outputs (like thermalization times, correlation times, and thermodynamic variables across different temperatures) are processed using **Python** (`pandas`, `numpy`, `matplotlib`).

The study includes:
- Calculation of thermalization and correlation times to ensure statistical independence.
- Observation of the spontaneous magnetization at the critical temperature ($T_c \approx 2.269$).
- Analysis of Specific Heat and Susceptibility divergences.
- Free Energy and Histogram analysis for different lattice sizes to perform Finite-Size Scaling.

### Sample Results

**Free Energy Landscape & Energy Histograms:**
Here are some of the visualizations produced during the analysis of the probability distributions near the critical temperature:

![Free Energy](Imagenes/EJ6EnergiaLibre.PNG)
![Energy Histogram](Imagenes/EJ6Histo.PNG)

## How to Run

> **Note:** The compiled binaries (`.exe`) and large raw data files (`.txt`, `.dat`, `.csv`) are excluded from version control to keep the repository clean. 

1. **Compile the Simulation:**
   Compile the C++ files using a standard compiler. For example:
   ```bash
   g++ IsingFinal.cpp -o IsingFinal.exe -O3
   ```
2. **Run the Simulation:**
   Execute the compiled binary to generate the raw data texts.
   ```bash
   ./IsingFinal.exe
   ```
3. **Analyze Data:**
   Run the corresponding Python scripts (e.g., `IsingFinalEJ2.py`) to process the output data and generate the plots.
   ```bash
   python IsingFinalEJ2.py
   ```
