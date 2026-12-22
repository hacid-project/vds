# OOPS! reports

## VDS 2.5.0 and its alignment module

[`oops-vds-2.5.0.xml`](oops-vds-2.5.0.xml) and [`oops-alignments-2.5.0.xml`](oops-alignments-2.5.0.xml): the responses
of the [OOPS!](https://oops.linkeddata.es/) REST service (all pitfalls, 2026-12-22), requested as for 2.4.0 (below). On
the terms of VDS and of the module, the same pitfalls as 2.4.0, and `vds:hasWindowLengthValue` among the datatype
properties with no range (P11): deliberate, as for the others (`xsd:duration` is outside the OWL 2 datatype map). The
disjoint unions and `vds:hasWindowLength` give none.

The other differences are on terms of DUL, which the service loads from the web: version 4.4, published on 2026-12-21,
while the reports of 2.4.0 are with 3.34 (VDS 2.4.0, submitted again on 2026-12-22, gives them too). Most are on
properties that are not in 3.34: P05 (wrong inverse relationships, critical), P24 and P25 on `dul:isEntityIncludedIn`,
declared as the inverse of itself; P24, P25 and P26 on `dul:closeTo`; a suggestion on `dul:isInScopeOf`. VDS uses none
of them. VDS and its alignment module are in OWL 2 DL (as read by the checks), consistent and coherent for HermiT with
DUL 4.4 too; `imports/DUL.owl` is still 3.34.

## VDS 2.4.0

[`oops-vds-2.4.0.xml`](oops-vds-2.4.0.xml): the response of the [OOPS!](https://oops.linkeddata.es/) REST service (all
pitfalls, 2026-12-16) on `vds.owl`, with its import of DUL. No critical pitfall. On the terms of VDS, the same pitfalls
as VDS 2.2.0 (see below), and `vds:hasDurationValue` among the datatype properties with no range (P11): deliberate, as
for the others (`xsd:duration` is outside the OWL 2 datatype map). `geo:Geometry` is no longer reported (P04, P08), the
GeoSPARQL axioms having moved to the alignment module. The other pitfalls are on DUL.

## The alignment module of VDS 2.4.0

[`oops-alignments-2.4.0.xml`](oops-alignments-2.4.0.xml): the response of OOPS! (all pitfalls, 2026-12-17) on
`alignments.owl`, with the import of VDS replaced by the content of VDS 2.4.0 (and its imports of DUL and PROV-O
kept). SKOS is not imported; its two mapping properties are declared as annotation properties. Besides those of VDS
(above) and of DUL:
- **P31, defining wrong equivalent classes (critical)**, on `vds:UnitOfMeasure` ≡ `qudt:Unit` and
  `vds:TemporalInterval` ≡ `time:Interval`. Assessed as a false positive: the two equivalences were stated after
  checking the definitions (every QUDT unit is a scale of values; `time:Interval` does not require a position on the
  time line) and the axioms of the other vocabularies with HermiT. The detection appears to rest on the names:
  `vds:Instant` ≡ `time:Instant`, and `vds:Region` ≡ `dul:Region` in VDS, are not reported.
- **P19, multiple domains or ranges (critical)**, on `prov:hadActivity` and `prov:hadRole`, as PROV-O defines them
  (as in 2.3.0); the module states nothing on them.
- **P30** (equivalent classes not declared) on `prov:Activity` and `dul:Action`, and on `prov:End` and `dul:Goal`:
  not equivalent (a DUL action has an agent that executes a task, a PROV-O activity need not; the end of an activity
  is not a goal); false positives due to similar names or comments.
- **P04, P08, P11, P13** on the terms of the vocabularies that the module declares (GeoSPARQL, OWL-Time, DCAT, Data
  Cube, QUDT), which are declared without annotations, domains or ranges, those of their vocabularies; and on terms
  of PROV-O, left to PROV-O.
- With SKOS no longer imported, the pitfalls on its terms are gone (P11, P13, and P32 on `skos:Concept` and
  `skos:Collection`, which have the labels of `dul:Concept` and `dul:Collection`).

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
