# OOPS! reports

## VDS 2.4.0

[`oops-vds-2.4.0.xml`](oops-vds-2.4.0.xml): the response of the [OOPS!](https://oops.linkeddata.es/) REST service (all
pitfalls, 2026-12-16) on `vds.owl`, with its import of DUL. No critical pitfall. On the terms of VDS, the same pitfalls
as VDS 2.2.0 (see below), and `vds:hasDurationValue` among the datatype properties with no range (P11): deliberate, as
for the others (`xsd:duration` is outside the OWL 2 datatype map). `geo:Geometry` is no longer reported (P04, P08), the
GeoSPARQL axioms having moved to the alignment module. The other pitfalls are on DUL.

## The alignment module of VDS 2.4.0

[`oops-alignments-2.4.0.xml`](oops-alignments-2.4.0.xml): the response of OOPS! (all pitfalls, 2026-12-16) on
`alignments.owl`, with the import of VDS replaced by the content of VDS 2.4.0 (and its import of DUL kept); SKOS is
loaded by the service, from the W3C (the full schema). Besides those of VDS (above) and of DUL:
- **P31, defining wrong equivalent classes (critical)**, on `vds:UnitOfMeasure` ≡ `qudt:Unit` and
  `vds:TemporalInterval` ≡ `time:Interval`. Assessed as a false positive: the two equivalences were stated after
  checking the definitions (every QUDT unit is a scale of values; `time:Interval` does not require a position on the
  time line) and the axioms of the other vocabularies with HermiT. The detection appears to rest on the names:
  `vds:Instant` ≡ `time:Instant`, and `vds:Region` ≡ `dul:Region` in VDS, are not reported.
- **P30** (equivalent classes not declared) on `prov:Activity` and `dul:Action`: not equivalent (a DUL action has an
  agent that executes a task; a PROV-O activity need not); a false positive due to similar names.
- **P32** (classes with the same label) on `skos:Concept` and `dul:Concept`, `skos:Collection` and `dul:Collection`:
  the labels are those of SKOS and DUL, which are reused unchanged.
- **P04, P08, P11, P13** on the terms of the other vocabularies that the module declares (GeoSPARQL, OWL-Time,
  PROV-O, DCAT, Data Cube, QUDT): they are declared without annotations, domains or ranges, which are those of their
  vocabularies; and on terms of SKOS, as defined by SKOS.
- The critical pitfall of the 2.3.0 module, P19 on `prov:hadActivity` and `prov:hadRole`, is gone: PROV-O is no longer
  imported.

## The alignment module of VDS 2.3.0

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
