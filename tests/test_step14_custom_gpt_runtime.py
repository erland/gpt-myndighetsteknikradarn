from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
def test_historical_custom_gpt_is_not_a_current_target():
    cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
    assert cfg['runtime']['custom_gpt']['enabled'] is False
    assert 'custom_gpt' not in cfg['build_system']['targets']
    assert (ROOT/'src/instructions/custom-gpt.md').is_file()
