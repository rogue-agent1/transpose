#!/usr/bin/env python3
"""transpose - Transpose rows and columns. Zero deps."""
import sys
def main():
    delim=sys.argv[sys.argv.index('-d')+1] if '-d' in sys.argv else '\t'
    rows=[line.rstrip().split(delim) for line in sys.stdin]
    if not rows:return
    maxcols=max(len(r) for r in rows)
    for r in rows:r.extend(['']*(maxcols-len(r)))
    for col in zip(*rows):print(delim.join(col))
if __name__=='__main__':main()
