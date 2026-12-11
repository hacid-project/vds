# OOPS! report of the alignment module (VDS 2.3.0)

[`oops-alignments-2.3.0.xml`](oops-alignments-2.3.0.xml): the response of the [OOPS!](https://oops.linkeddata.es/)
REST service (all pitfalls, 2026-12-11) on `alignments.owl`, with the import of VDS replaced by the content of VDS
(and its import of DUL kept); PROV-O is loaded by the service.

- **On the terms of VDS, the same pitfalls as VDS 2.2.0**, already reviewed (see the CCKG ontology-quality notes): P11
  on its six datatype properties of values, P24 on the closure axioms of `Variable`, `FiniteVariable` and
  `DeterministicVariable` (false positives), and the suggestion of transitivity for the relations between dimensional
  spaces. The module adds none.
- **The only critical pitfall, P19** (multiple domains or ranges), is on `prov:hadActivity` and `prov:hadRole`, as
  defined by PROV-O itself; the module states nothing on them.
- **P04** (unconnected elements) on `geo:Geometry`, `time:Instant` and `time:TemporalEntity`: the classes of
  GeoSPARQL and OWL-Time that are declared, not imported (see the comment of the module). P08, P13, P30 and the
  suggestions on terms of PROV-O and DUL are left to those ontologies (P30 on `prov:Activity` and `dul:Activity` is a
  false positive due to the same name).
