#!/usr/bin/env python3
"""Bitset operations — set, clear, test, and, or, xor."""
import argparse
class BitSet:
    def __init__(self, size=64): self.bits = 0; self.size = size
    def set(self, i): self.bits |= (1 << i)
    def clear(self, i): self.bits &= ~(1 << i)
    def test(self, i): return bool(self.bits & (1 << i))
    def count(self): return bin(self.bits).count("1")
    def __repr__(self): return bin(self.bits)[2:].zfill(self.size)
def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd")
    for c in ["set","clear","test","count","show","and","or","xor"]:
        s = sub.add_parser(c)
        if c in ("and","or","xor"): s.add_argument("a"); s.add_argument("b")
        elif c in ("set","clear","test"): s.add_argument("value", type=int); s.add_argument("bit", type=int)
        elif c in ("count","show"): s.add_argument("value", type=int)
    a = p.parse_args()
    if a.cmd in ("and","or","xor"):
        x, y = int(a.a), int(a.b)
        r = {"and": x&y, "or": x|y, "xor": x^y}[a.cmd]
        print(f"{r} (0b{bin(r)[2:]})")
    elif a.cmd == "set": print(a.value | (1 << a.bit))
    elif a.cmd == "clear": print(a.value & ~(1 << a.bit))
    elif a.cmd == "test": print("set" if a.value & (1 << a.bit) else "clear")
    elif a.cmd == "count": print(bin(a.value).count("1"))
    elif a.cmd == "show": print(bin(a.value))
if __name__ == "__main__": main()
