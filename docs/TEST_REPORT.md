# Test Report

Run tests with `python -m unittest discover -s tests -v`.

| Test | Expected result |
|---|---|
| Add stock | Quantity increases |
| Remove stock | Quantity decreases |
| Remove more than available | Operation is rejected |
| Low stock check | Products at/below minimum are listed |
| Negative product price | Input is rejected |

Record the actual result and date after running tests on your team's computers.
