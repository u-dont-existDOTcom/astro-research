# Mastro research tools

These tools provide reusable analysis and validation code. They do not include the proprietary Mastro program, its database, licensed keyword corpus, personal birth records, interview answers or person-level outputs.

Use Python 3.12 and the repository's declared environment/bootstrap path. Public tests use invented fixtures only. Do not commit actual chart inputs, exported trees, event histories, keyword vectors, source correspondence or analysis outputs.

The analysis scripts accept local input/output paths. Treat those files as private research material and keep them outside tracked public paths. A complete run must bind the exact software version, source inputs, settings, calculation receipts and output hashes. Partial or failed captures must not be promoted to research results.

`forecast_rule_test.py` implements the public peak-window comparison as a generic calculation. It requires pre-exported curve maxima and an event list whose theme mapping was fixed before viewing the curves. Public tests validate arithmetic only; they do not validate a private chart or establish predictive accuracy.
