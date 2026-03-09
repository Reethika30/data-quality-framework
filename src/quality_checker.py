"""Automated data quality checker with configurable rules."""
import pandas as pd
import yaml
import json
from datetime import datetime

class DataQualityChecker:
    def __init__(self, config_path='config/quality_rules.yml'):
        with open(config_path) as f:
            self.rules = yaml.safe_load(f)
        self.results = []

    def check_nulls(self, df, table_name, columns, threshold=0.05):
        for col in columns:
            null_rate = df[col].isnull().mean()
            passed = null_rate <= threshold
            self.results.append({
                'table': table_name, 'check': 'null_rate', 'column': col,
                'value': round(null_rate, 4), 'threshold': threshold,
                'passed': passed, 'checked_at': datetime.utcnow().isoformat()
            })

    def check_duplicates(self, df, table_name, key_columns):
        dup_count = df.duplicated(subset=key_columns).sum()
        passed = dup_count == 0
        self.results.append({
            'table': table_name, 'check': 'duplicates', 'column': str(key_columns),
            'value': int(dup_count), 'threshold': 0,
            'passed': passed, 'checked_at': datetime.utcnow().isoformat()
        })

    def check_row_count(self, df, table_name, min_rows, max_rows):
        count = len(df)
        passed = min_rows <= count <= max_rows
        self.results.append({
            'table': table_name, 'check': 'row_count', 'column': None,
            'value': count, 'threshold': f'{min_rows}-{max_rows}',
            'passed': passed, 'checked_at': datetime.utcnow().isoformat()
        })

    def check_referential_integrity(self, df, table_name, col, ref_df, ref_col):
        orphans = set(df[col]) - set(ref_df[ref_col])
        passed = len(orphans) == 0
        self.results.append({
            'table': table_name, 'check': 'referential_integrity',
            'column': col, 'value': len(orphans), 'threshold': 0,
            'passed': passed, 'checked_at': datetime.utcnow().isoformat()
        })

    def report(self):
        total = len(self.results)
        passed = sum(1 for r in self.results if r['passed'])
        failed = total - passed
        print(f"\n{'='*50}")
        print(f"Data Quality Report — {datetime.utcnow().strftime('%Y-%m-%d %H:%M')}")
        print(f"{'='*50}")
        print(f"Total Checks: {total} | ✅ Passed: {passed} | ❌ Failed: {failed}")
        print(f"Quality Score: {passed/total*100:.1f}%\n")
        for r in self.results:
            status = '✅' if r['passed'] else '❌'
            print(f"  {status} {r['table']}.{r['check']}({r['column']}) = {r['value']}")
        return self.results

if __name__ == '__main__':
    # Demo with sample data
    customers = pd.DataFrame({
        'customer_id': ['C001', 'C002', 'C003', 'C004', 'C005'],
        'name': ['Alice', 'Bob', None, 'David', 'Emma'],
        'email': ['a@e.com', 'b@e.com', 'c@e.com', None, 'e@e.com']
    })
    orders = pd.DataFrame({
        'order_id': ['O1', 'O2', 'O3'],
        'customer_id': ['C001', 'C002', 'C999']  # C999 is orphan
    })

    checker = DataQualityChecker.__new__(DataQualityChecker)
    checker.results = []
    checker.check_nulls(customers, 'customers', ['name', 'email'], threshold=0.1)
    checker.check_duplicates(customers, 'customers', ['customer_id'])
    checker.check_row_count(customers, 'customers', 3, 1000)
    checker.check_referential_integrity(orders, 'orders', 'customer_id', customers, 'customer_id')
    checker.report()
