import java.io.File;
import java.util.HashSet;
import java.util.Set;
import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.model.AxiomType;
import org.semanticweb.owlapi.model.OWLAxiom;
import org.semanticweb.owlapi.model.OWLOntology;
import org.semanticweb.owlapi.model.OWLOntologyManager;
import org.semanticweb.owlapi.model.parameters.Imports;

class CountAxioms {
    public static void main(String[] paths) throws Exception {
        if (paths.length == 0) {
            throw new IllegalArgumentException("Supply the authored OWL file(s) to count.");
        }
        Set<OWLAxiom> logical = new HashSet<>();
        for (String path : paths) {
            OWLOntologyManager manager = OWLManager.createOWLOntologyManager();
            OWLOntology ontology = manager.loadOntologyFromOntologyDocument(new File(path));
            for (OWLAxiom axiom : ontology.getLogicalAxioms(Imports.EXCLUDED)) {
                logical.add(axiom.getAxiomWithoutAnnotations());
            }
        }
        int schema = 0;
        int assertions = 0;
        for (OWLAxiom axiom : logical) {
            if (AxiomType.TBoxAndRBoxAxiomTypes.contains(axiom.getAxiomType())) {
                schema++;
            } else if (AxiomType.ABoxAxiomTypes.contains(axiom.getAxiomType())) {
                assertions++;
            } else {
                throw new IllegalArgumentException("Unsupported logical axiom: " + axiom);
            }
        }
        System.out.printf("TBox+RBox=%d  ABox=%d  Total=%d%n", schema, assertions, logical.size());
    }
}
