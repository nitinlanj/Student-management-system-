# Student-management-system-
This is basic student management that will provide marksheet of students according to your data

# Student Management System

A console-based student marksheet generator built with Python and Pandas.

## Features
- Multiple students data entry
- Multiple subjects support
- Automatic grade calculation
- Pass/Fail/Back result system
- Percentage calculation

## Grade System
| Marks | Grade |
|-------|-------|
| 90-100 | A+ |
| 85-89  | A  |
| 80-84  | B+ |
| 70-79  | B  |
| 55-69  | C  |
| 33-54  | D  |
| 0-32   | F  |

## Result System
- **PPROM** - Pass Promoted (No F grade)
- **BPROM** - Back Promoted (Less than 50% F)
- **FAIL** - Fail (50% or more F grades)

## Requirements
pip install pandas

## How to Run
python student_management.py
