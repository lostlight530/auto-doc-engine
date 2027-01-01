# Document engineering implementation

Current source for binding, AST structure, conversion and evidence identity. The artifact record and lineage modules preserve declared relationships; renderer and sync do not prove content correctness. The five experimental helpers (async conduit, memory lattice, restart protocol, self-observation and template prewarm) retain compatibility names and are not integrated in the canonical renderer.

**Maintenance:** Implementation or contract change, reproducible bug, or new supported format; consult the architecture, then test the exact changed behavior.

## Governing references

- [Current owner](../docs/01-source-and-explanation/ARCHITECTURE.md)

## Retained contents

- [artifact_lineage.py](artifact_lineage.py)
- [artifact_record.py](artifact_record.py)
- [ast_engine.py](ast_engine.py)
- [async_conduit.py](async_conduit.py)
- [cross_ref.py](cross_ref.py)
- [doctor.py](doctor.py)
- [frontmatter.py](frontmatter.py)
- [incremental.py](incremental.py)
- [maintenance_cadence.py](maintenance_cadence.py)
- [memory_lattice.py](memory_lattice.py)
- [readability.py](readability.py)
- [renderer.py](renderer.py)
- [restart_protocol.py](restart_protocol.py)
- [ro_crate.py](ro_crate.py)
- [sarif.py](sarif.py)
- [self_observe.py](self_observe.py)
- [sync.py](sync.py)
- [template_prewarm.py](template_prewarm.py)
