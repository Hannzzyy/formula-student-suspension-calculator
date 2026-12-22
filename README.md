# Formula Student Suspension Calculator

A Python tool for Formula Student suspension design calculations, developed from my work on a double wishbone pushrod suspension system.

## What It Does

Calculates:
- Wheel rate from spring rate and motion ratio
- Ride natural frequency for one corner of the car
- Required spring rate to achieve a target ride frequency

## Formulas Used

- Wheel rate: Kw = Ks x MR^2
- Natural frequency: f = (1 / 2pi) x sqrt(Kw / m)

Where Ks is spring rate (N/mm), Kw is wheel rate (N/mm), MR is motion ratio, and m is sprung mass per corner (kg).

## How to Run

python suspension_calculator.py

## Example

Input: Spring rate 30 N/mm, Motion ratio 0.7, Sprung mass 65 kg, Target frequency 2.5 Hz

Output: Wheel rate 14.70 N/mm, Natural frequency 2.39 Hz, Required spring rate 32.73 N/mm

## Tools Used

Python, PyCharm, Git

## Author

Hanan Omar - Electrical & Electronics Engineering student, majoring in Control Systems, Strathmore University. Formula Student suspension design and Robotics Team President and Schematics Lead.