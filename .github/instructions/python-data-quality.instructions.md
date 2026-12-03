---
applyTo: "**/*.py,**/*.ipynb"
---

# Python Data Quality Instructions

- Write clean, readable, and reproducible Python code.
- Use meaningful variable names and clear comments.
- Never modify original files inside `data/raw/`.
- Never upload raw datasets to GitHub.
- Print row counts before and after every merge or deletion.
- Validate merge keys and relationships.
- Verify that total orders remain unchanged after merging.
- Check missing values, duplicates, invalid values, and outliers.
- Do not delete records without justification.
- Document all cleaning decisions in `docs/cleaning_decisions.md`.
- Verify results before proceeding to the next task.
