#!/usr/bin/env python3
"""Strip terminal colors and CSI formatting from Linux log text"""
import sys
import re
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--text')
args = p.parse_args()
pattern = re.compile(r'(?:\x1b\[|\x9b)[0-?]*[ -/]*[@-~]')
for line in ([args.text] if args.text is not None else sys.stdin):
    sys.stdout.write(pattern.sub('',line))
