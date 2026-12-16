"""Write the Turtle copy of each ontology of the repository (<name>.owl, RDF/XML, edited with Protégé), which
w3id.org serves to clients that ask for text/turtle. With --check, only check that each copy is up to date.

Usage: python3 scripts/turtle.py [--check]   (needs rdflib)"""
import glob, os, sys
import rdflib
from rdflib.compare import isomorphic

PREFIXES = {"dul": "http://www.ontologydesignpatterns.org/ont/dul/DUL.owl#", "vds": "https://w3id.org/vds/",
            "cliso": "https://w3id.org/cliso/", "dnswf": "https://w3id.org/dnswf/",
            "skos": "http://www.w3.org/2004/02/skos/core#", "dcterms": "http://purl.org/dc/terms/",
            "prov": "http://www.w3.org/ns/prov#", "vann": "http://purl.org/vocab/vann/",
            "dcat": "http://www.w3.org/ns/dcat#", "geo": "http://www.opengis.net/ont/geosparql#",
            "time": "http://www.w3.org/2006/time#", "qb": "http://purl.org/linked-data/cube#",
            "qudt": "http://qudt.org/schema/qudt/", "sosa": "http://www.w3.org/ns/sosa/"}
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
stale = []
for owl in sorted(glob.glob(os.path.join(root, "*.owl"))):
    ttl = owl[:-4] + ".ttl"
    g = rdflib.Graph().parse(owl, format="xml")
    if "--check" in sys.argv:
        if not os.path.exists(ttl) or not isomorphic(g, rdflib.Graph().parse(ttl, format="turtle")):
            stale.append(os.path.basename(ttl))
        continue
    for p, ns in PREFIXES.items(): g.bind(p, ns, replace=True)
    g.serialize(ttl, format="turtle")
    print("wrote", os.path.basename(ttl), len(g), "triples")
if stale:
    sys.exit("out of date (run python3 scripts/turtle.py): " + ", ".join(stale))
