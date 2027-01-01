# Jinja2 document source templates

paper_summary.j2 renders declared paper data, project_status.j2 renders milestone/health inputs, and weekly_report.j2 renders a supplied weekly project snapshot. They preserve a supplied generation date and omit an undeclared date; none represents a scheduled task or actual research output.

**Maintenance:** Update in place when input/output schema or rendering behavior changes; run test_doc_examples against the shipped templates.

## Governing references

- [Current owner](../../tests/test_doc_examples.py)

## Retained contents

- [paper_summary.j2](paper_summary.j2)
- [project_status.j2](project_status.j2)
- [weekly_report.j2](weekly_report.j2)
