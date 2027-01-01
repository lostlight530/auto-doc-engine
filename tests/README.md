# Revision-scoped engineering tests

Tests exercise document parsing/rendering, frontmatter, cross-reference and diagnostics, artifact/lineage and cross-repo contracts, CLI plans and maintenance scanner boundaries. Test definitions are current verification tools, not stored execution receipts; fixture outputs are transient.

**Maintenance:** Change with implemented behavior and new reproducible regressions, and run the supported Makefile targets with actual environment. Do not treat an unexecuted or skipped check as passing.

## Governing references

- [Local test entries](../Makefile)
- [Current engineering contract](../docs/01-source-and-explanation/README.md)

## Retained contents

- [test_agent_plan.py](test_agent_plan.py)
- [test_all.py](test_all.py)
- [test_artifact_record.py](test_artifact_record.py)
- [test_cross_ref.py](test_cross_ref.py)
- [test_cross_repo_contract.py](test_cross_repo_contract.py)
- [test_diagnostics.py](test_diagnostics.py)
- [test_doc_examples.py](test_doc_examples.py)
- [test_doctor.py](test_doctor.py)
- [test_frontmatter.py](test_frontmatter.py)
- [test_incremental.py](test_incremental.py)
- [test_maintenance_scan_scope.py](test_maintenance_scan_scope.py)
- [test_negative_control_evidence.py](test_negative_control_evidence.py)
- [test_readability.py](test_readability.py)
- [test_readme_contract.py](test_readme_contract.py)
- [test_sarif.py](test_sarif.py)
- [test_tool_cli.py](test_tool_cli.py)
