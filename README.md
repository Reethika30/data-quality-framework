# ✅ Automated Data Quality Framework

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![dbt](https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white)
![Snowflake](https://img.shields.io/badge/Snowflake-29B5E8?style=for-the-badge&logo=snowflake&logoColor=white)
![Airflow](https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

## 🎯 Problem
Data quality issues silently break dashboards and reports. By the time stakeholders notice, trust is already damaged.

## 💡 Solution
Automated monitoring tool tracking freshness, schema compliance, and referential integrity across 50+ datasets. Airflow orchestrates hourly checks. Power BI dashboard lets analysts self-serve quality scores.

## 📊 Checks Implemented
| Check | Description | Frequency |
|-------|------------|-----------|
| Freshness | Data updated within SLA window | Hourly |
| Schema | Column names, types match expected | On load |
| Null Rate | Critical columns below threshold | Hourly |
| Duplicates | Primary key uniqueness | Hourly |
| Referential Integrity | Foreign keys resolve | Daily |
| Row Count | Within expected range | Hourly |
| Value Range | Numeric columns within bounds | Daily |

## 📈 Impact
- Reduced data quality incidents reaching production by **80%**
- Saved **5+ hours/week** of manual QA

## 🚀 How to Run
```bash
pip install pandas pyyaml
python src/quality_checker.py
dbt test
```

## 📜 License
MIT
