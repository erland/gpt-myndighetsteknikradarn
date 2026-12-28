#!/usr/bin/env python3
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
parity=yaml.safe_load((ROOT/'runtime-parity.yaml').read_text())
active={d['runtime_id'] for d in cfg['build_system']['runtime_targets'].values()}
assert len(active)==6
assert set(parity['registered_runtimes'])==active|{'chatgpt_custom'}
assert {rid for rid,d in parity['runtimes'].items() if d['active']}==active
assert cfg['runtime']['custom_gpt']['enabled'] is False
assert set(parity['compared_categories'])=={'behavior','capability','artifact','workspace_state','tool'}
for rid,d in parity['runtimes'].items():
    assert d['host_verification']=='not_run' or d['host_verification']=='verified'
print('RUNTIME PARITY: contract PASS (not host verification)')
