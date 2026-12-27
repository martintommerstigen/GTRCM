"""Create a new learning generation from 13,000 available receipts."""
import argparse
from pathlib import Path
from shadow6 import snapshot
from motion_transfer import run
from motion_artifact import save_new,research_path

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('artifact',type=Path)
    args=parser.parse_args()
    path=research_path(Path(__file__).resolve().parent,args.artifact)
    rows=snapshot()
    if len(rows)<13000:
        raise ValueError('original training protocol requires 13000 receipts; keep old generation')
    artifact={}
    run(rows,artifact,train_only=True)
    save_new(path,artifact)
    print('created new local model with',artifact['train'],'rolls and preserved sufficient statistics')
