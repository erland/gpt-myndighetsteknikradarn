#!/usr/bin/env python3
"""Verify canonical delivery readiness; does not certify live runtime/evals."""
from pathlib import Path
import argparse, subprocess, sys
import yaml
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--project-root',default='.')
    parser.add_argument('--version')
    args=parser.parse_args()
    root=Path(args.project_root).resolve()
    cfg=yaml.safe_load((root/'gpt-project.yaml').read_text())
    version=args.version or cfg['project']['version']
    zip_file=root/'dist'/f"{cfg['project']['id']}-project-{version}.zip"
    for cmd in (
        ['scripts/validate_runtime_parity.py'],
        ['scripts/validate_distributions.py','--project-root','.'],
        ['scripts/validate_generated_delivery.py','--project-root','.','--dist-dir','dist','--project-zip',str(zip_file),'--version',version,'--require-current-targets'],
    ):
        subprocess.run([sys.executable,*cmd],cwd=root,check=True)
    print('Structural release candidate checks: PASS; live host checks separate')
    return 0
if __name__=='__main__': raise SystemExit(main())
