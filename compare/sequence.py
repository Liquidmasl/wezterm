"""Kitty Unicode placeholder sequence, run in the terminal under test.

Draws image A through a 20x6 placeholder grid (placement id 1), then steps
every 3 seconds: retransmit B without a new placement, put the placement
again, shrink it to c=10, grow it back to c=20. Compare with kitty.

usage: python3 sequence.py [dir with A.png and B.png]
"""
import base64, os, sys, time
D = [0x0305,0x030D,0x030E,0x0310,0x0312,0x033D,0x033E,0x033F,0x0346,0x034A,0x034B,0x034C,0x0350,0x0351,0x0352,0x0357,0x035B,0x0363,0x0364,0x0365,0x0366,0x0367,0x0368,0x0369]
d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
w = sys.stdout.write
def f(): sys.stdout.flush()
def apc(c, p=''): w(f"\x1b_G{c};{p}\x1b\\" if p else f"\x1b_G{c}\x1b\\")
def tx(i, path):
    b = base64.standard_b64encode(open(path, 'rb').read()).decode()
    ch = [b[n:n+4096] for n in range(0, len(b), 4096)]
    for n, c in enumerate(ch):
        m = 1 if n < len(ch) - 1 else 0
        apc(f"a=t,f=100,i={i},q=2,m={m}" if n == 0 else f"m={m}", c)
def put(i, c, r): apc(f"a=p,U=1,i={i},p=1,c={c},r={r},q=2")
def grid(i, c, r):
    w("\x1b[3;1H")
    for y in range(r):
        w(f"\x1b[38;2;0;0;{i}m\x1b[58;2;0;0;1m\x1b[48;2;70;70;70m" + ''.join('\U0010EEEE' + chr(D[y]) + chr(D[x]) for x in range(c)) + "\x1b[0m\r\n")
def label(t): w(f"\x1b[1;1H\x1b[2K{t}"); f()
w("\x1b[2J")
tx(7, f"{d}/A.png"); put(7, 20, 6); grid(7, 20, 6); label("1 A shown"); time.sleep(3)
tx(7, f"{d}/B.png"); label("2 retransmit B, no re-put"); time.sleep(3)
put(7, 20, 6); label("3 re-put same grid"); time.sleep(3)
put(7, 10, 6); label("4 shrink to c=10"); time.sleep(3)
put(7, 20, 6); label("5 grow back to c=20"); time.sleep(3)
