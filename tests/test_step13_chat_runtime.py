from pathlib import Path
import json, subprocess, sys, zipfile
import yaml
ROOT=Path(__file__).resolve().parents[1]
def test_current_distribution_suite(tmp_path):
    import shutil
    clone=tmp_path/'project'
    shutil.copytree(ROOT,clone,ignore=shutil.ignore_patterns('build','dist','.git','__pycache__','.pytest_cache'))
    cfg=yaml.safe_load((clone/'gpt-project.yaml').read_text())
    version=cfg['project']['version']
    subprocess.run([sys.executable,'scripts/build_distributions.py','--project-root','.','--version',version],cwd=clone,check=True)
    subprocess.run([sys.executable,'scripts/validate_distributions.py','--project-root','.'],cwd=clone,check=True)
    subprocess.run([sys.executable,'scripts/validate_generated_delivery.py','--project-root','.','--dist-dir','dist','--version',version,'--require-current-targets'],cwd=clone,check=True)
    files=list((clone/'dist').glob('*.zip'))
    assert len(files)==8
    for p in files:
        with zipfile.ZipFile(p) as z:
            assert z.testzip() is None
            if '-project-' not in p.name:
                assert not any(n.endswith('.zip') for n in z.namelist())
    with zipfile.ZipFile(clone/'dist'/f"myndighetsteknikradarn-chat-{version}.zip") as z:
        names=z.namelist()
        assert 'START-HERE.md' in names and 'assistant/instructions.md' in names
        assert 'scripts/score_assessment.py' in names
        assert any(n.endswith('references/search-plans.yaml') for n in names)
        assert not any(n.endswith('scripts/run_evals.py') for n in names)
        assert 'Pass 5: sammanställning' in z.read('assistant/instructions.md').decode()
