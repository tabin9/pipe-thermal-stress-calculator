# Pipe Thermal Stress & Expansion Calculator

## Overview
This project is a simplified engineering tool inspired by Bentley AutoPIPE.
It calculates:
- Free thermal expansion of a pipe due to temperature change
- Axial thermal stress when pipe expansion is fully restrained

## Engineering Concepts Used
- Thermal expansion of materials
- Axial thermal stress
- Effect of pipe supports and restraints

## Formulae Used
ΔL = α × L × ΔT  
σ = E × α × ΔT  

## Materials Supported
- Carbon Steel
- Stainless Steel

## Assumptions
- Linear elastic material behavior
- Uniform temperature change
- No pressure, bending, or dynamic loads
- Fully restrained axial condition for stress calculation

## How to Run
```bash
python pipe_stress.py