# 3. South African Households - Household Monthly Salaries

## Overview
This project analyses average household monthly salaries in South Africa by province from 2018 to 2022, using Google Sheets.

The workbook `Average_household_monthly_salaries_in_SA.xlsx` contains 4 sheets: raw data, calculations, summary, and charts.

## The Excel File - What's Inside

### Sheet 1: Data
Raw data of average household monthly salaries per province for each year.
- Columns: Province, 2018, 2019, 2020, 2021, 2022
- Provinces: Eastern Cape, Free State, Gauteng, KwaZulu-Natal, Limpopo, Mpumalanga, Northern Cape, North West, Western Cape
- Source: Household survey data

### Sheet 2: Summary by Province
Summary statistics calculated for each province across 2018-2022.
- Average salary per province over 5 years
- Highest and lowest year for each province
- Shows which provinces consistently earn more or less

### Sheet 3: Summary by Year
Summary statistics calculated for each year across all provinces.
- Average, Median, Minimum, Maximum and Range for each year
- Used to see how salaries changed over time in South Africa

Example for 2020:
| Measure | Value |
| --- | --- |
| Highest | Gauteng - R34,966 |
| Lowest | Eastern Cape - R25,785 |
| Range | R9,181 |
| Average | R30,718 |
| Median | R29,867 |

### Sheet 4: Charts
Visual analysis of the data.
- Bar chart: Average household monthly salary per province (2018-2022)
- Line chart: Salary trend over time by province
- Comparison chart: Gauteng vs Western Cape vs Eastern Cape

## Key Findings
1. **Gauteng is highest every year** - Gauteng has the highest household salaries in all years, peaking at R34,966 in 2020.
2. **Western Cape is second highest** - Consistently above the national average.
3. **Eastern Cape is lowest every year** - Eastern Cape has the lowest salaries, R25,785 in 2020.
4. **Large gap between provinces** - In 2020, the gap between highest and lowest was R9,181.
5. **Salaries are unequal** - The average (R30,718) is higher than the median (R29,867) in 2020, meaning a few high-earning provinces pull the average up.

## Tools Used
- Google Sheets for cleaning, calculations and charts
- Excel file for sharing the full workbook
- Formulas used: `AVERAGE`, `MEDIAN`, `MAX`, `MIN`, `MAX - MIN` for Range

## Files in this folder
| File | Description |
| --- | --- |
| `README.md` | This file - project explanation |
| `Average_household_monthly_salaries_in_SA.xlsx` | Full workbook with 4 sheets |
| `household-salaries.py` | Python script for verification |

## How to Use
1. Download the `.xlsx` file
2. Open Sheet 1 to see the raw data
3. Check Sheet 2 and 3 for the calculations
4. Check Sheet 4 for the charts
