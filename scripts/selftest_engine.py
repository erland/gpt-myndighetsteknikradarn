"""Offline smoke test for the actual runtime helpers in the standalone Engine."""
from pathlib import Path
import tempfile
import yaml
import deduplicate_evidence, generate_search_plan, reconcile_coverage, research_state
import rank_contacts, score_assessment, render_result, export_report
ROOT = Path(__file__).resolve().parents[1]
def main():
    assert deduplicate_evidence.canonicalize_url('https://example.org/a?utm_source=x') == 'https://example.org/a'
    assert generate_search_plan.build('Myndighet','OpenShift')
    data = yaml.safe_load((ROOT/'examples/research-run-coverage.yaml').read_text())
    assert reconcile_coverage.reconcile(data['research_run'])['valid']
    assert research_state.fingerprint({'a':1,'b':2}) == research_state.fingerprint({'b':2,'a':1})
    assert rank_contacts.ranking_score({'role_status':'former'}) == 0
    data=yaml.safe_load((ROOT/'examples/presentation-result.yaml').read_text())
    # Real render and PDF paths using the original fixture shape from regression tests.
    assert render_result.render(data)
    with tempfile.TemporaryDirectory() as td:
        target=Path(td)/'report.pdf'
        export_report.render_pdf(data,target)
        assert target.read_bytes().startswith(b'%PDF')
    scores=yaml.safe_load((ROOT/'examples/scoring-assessments.yaml').read_text())
    assert score_assessment.assess({'evidence':scores['examples'][0]['evidence']})['score'] >= 85
    print('Engine selftest: PASS')
if __name__ == '__main__': main()
