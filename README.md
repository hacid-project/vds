# VDS: Variables and Dimensional Spaces

An OWL ontology of variables (dependent or independent, deterministic or random, derived, aggregating), the
dimensional spaces they take values on (continuous or discrete, quantized, composed of other spaces), and the
datasets that serialize them. It is domain-agnostic; its first application is the
[Climate Change Knowledge Graph](https://w3id.org/climate-change-kg) (CCKG), through
[CliSO](https://github.com/hacid-project/cliso).

| | |
|:--|:--|
| Ontology IRI | `https://w3id.org/vds` |
| Namespace and prefix | `https://w3id.org/vds/`, `vds:` |
| Version | 2.0.2 (`https://w3id.org/vds/2.0.2/`) |
| Imports | [DOLCE+DnS Ultralite](http://www.ontologydesignpatterns.org/ont/dul/DUL.owl) (DUL) 3.34 |
| Creators | Miguel Ceriani ([0000-0002-5074-2112](https://orcid.org/0000-0002-5074-2112)), Andrea Giovanni Nuzzolese ([0000-0003-2928-9496](https://orcid.org/0000-0003-2928-9496)) |
| Licence | [CC BY 4.0](LICENSE) |
| Citation | [`CITATION.cff`](CITATION.cff); all versions: [10.5281/zenodo.24715690](https://doi.org/10.5281/zenodo.24715690) |

> **Status (2026-12-02): released, IRIs pending.** Version 2.0.2 is released and archived on
> Zenodo ([10.5281/zenodo.24750493](https://doi.org/10.5281/zenodo.24750493); see [Changes in 2.0.2](#changes-in-202)); the IRIs above resolve once the w3id.org pull request for `/vds/` is merged. Until then the ontology is
> published as the HACID data module, `https://w3id.org/hacid/onto/data`, from
> [`hacid-project/knowledge-graph`](https://github.com/hacid-project/knowledge-graph).

## History

VDS was the data module of the ontology network of the [HACID project](https://www.hacid-project.eu/)
(`https://w3id.org/hacid/onto/data`, prefix `data:`, version 1.0), described in M. Ceriani, A. G. Nuzzolese,
*Formalising Data Structures Without Overdoing It: an Ontology for Dependency, Composition, and Value-Space Structure
of Variables and Datasets*, WOP 2026. The history of this repository is that of the module in
`hacid-project/knowledge-graph`, extracted with `git filter-repo` (pull request numbers in the old commit messages
refer to that repository).

Version 2.0 changes, with respect to the data module 1.0:

- **Name and namespace:** `data:` becomes `vds:`; the local names are unchanged.
- **Based on DUL directly**, in place of the HACID top-level, whose terms it used are replicas of DUL terms
  (`top:hasRegion` becomes `dul:hasRegion`, `top:parametrises` becomes `dul:parametrizes`, and so on).
- **Terms of the top-level that are not in DUL** and that VDS needs are now defined here: `vds:hasExactRegion`,
  `vds:hasApproximateRegion` (and inverses), `vds:hasUnitOfMeasure` (and inverse; range `dul:UnitOfMeasure`), and
  `vds:Interval` with its boundaries (`vds:hasLowerBoundary`, `vds:hasUpperBoundary`, inverses,
  `vds:lowerBoundaryValue`, `vds:upperBoundaryValue`). `top:startTime` and `top:endTime`, super-properties of the
  start and end date-times, become `dul:hasIntervalDate`.
- The four terms that were already deprecated (`data:hasDiscretization`, `data:isDiscretizationFor`,
  `data:IntervalSampling`, `data:Sampling`) are not carried over; their replacements are `vds:adoptsQuantization`,
  `vds:isQuantizationAdoptedBy`, `vds:RegularPointSampling` and `vds:PointSampling`.

[`legacy/renamed-terms.tsv`](legacy/renamed-terms.tsv) lists the terms whose IRI changes other than by the prefix.
[`legacy/hacid-data.ttl`](legacy/hacid-data.ttl) (and `.owl`) is the bridge to be served at the old IRI: it imports
VDS and declares each old term deprecated, equivalent to its new term and replaced by it (`dcterms:isReplacedBy`),
so that data and queries with the old IRIs keep their meaning.

## Changes in 2.0.2

A patch version, after a check with [OOPS!](https://oops.linkeddata.es/) (2026-12-02), which found no critical pitfall.
It changes no inference: the new axioms were already entailed through DUL.

- **Explicit ranges and domains.** The object properties of the resolution, period and offset of a quantization
  (`vds:hasResolution`, `vds:hasExactResolution`, `vds:hasApproximateResolution`, `vds:hasInPeriodResolution`,
  `vds:hasPeriod`, `vds:hasOffset`) now state their range, `dul:Region`, which they inherited from `dul:hasRegion`; their
  inverses state the same class as domain. The datatype counterparts (`vds:hasResolutionValue` and the others) keep no
  range on purpose: their values are numbers or durations, and `xsd:duration` is not in the OWL 2 datatype map.
- **Label of `vds:Region`.** "Region of a dimensional space", so that it differs from the label of `dul:Region`, its
  super-class.

Left as they are, after review: the universal restrictions `vds:Variable`, `vds:FiniteVariable` and
`vds:DeterministicVariable` ⊑ ∀`dul:hasPart`.(the same class), which OOPS! reports as recursive definitions, and the
suggestion of making `vds:hasSubDimensionalSpace` transitive (it would add inferred triples on the endpoints of the
knowledge graphs that use VDS).

## Files

| Path | Content |
|:--|:--|
| [`vds.owl`](vds.owl) | The ontology (RDF/XML, edited with Protégé) |
| [`vds.ttl`](vds.ttl) | The same in Turtle, generated by `python3 scripts/turtle.py` (a GitHub action checks that it is up to date) |
| [`imports/DUL.owl`](imports/DUL.owl), [`catalog-v001.xml`](catalog-v001.xml) | A copy of DUL 3.34, which Protégé loads in place of the online one |
| [`competency-questions.md`](competency-questions.md) | The competency questions of the module |
| [`doc/`](doc/) | The review of its alignment with the HACID top-level and the diagrams (`doc/visual/`; their labels still use the prefixes `data:` and `top:`) |
| [`legacy/`](legacy/) | The bridge for the old IRIs and the table of renamed terms |

## Checks

With DUL, VDS, [CliSO](https://github.com/hacid-project/cliso) and [DnS Workflows](https://github.com/hacid-project/dnswf)
are consistent and coherent for HermiT, and they accept every one-hop usage pattern of release 1.2.1 of the CCKG
rewritten with the new IRIs (312 edge signatures and all the characteristic sets of its nodes). The scripts are in
`notes/ontology-decoupling/` of the CCKG manuscript repository (`check_new.sh`).
