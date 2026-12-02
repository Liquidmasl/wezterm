"""Aspect fit check for kitty Unicode placeholders.

A square image in a 30x8 grid and a wide image in a 10x14 grid. Kitty fits
each into its grid with the aspect ratio kept, centred.

usage: python3 aspect.py [dir with square.png and wide.png]
"""
import base64, os, sys, time
D = [0x0305,0x030D,0x030E,0x0310,0x0312,0x033D,0x033E,0x033F,0x0346,0x034A,0x034B,0x034C,0x0350,0x0351,0x0352,0x0357,0x035B,0x0363,0x0364,0x0365,0x0366,0x0367,0x0368,0x0369,0x036A,0x036B,0x036C,0x036D,0x036E,0x036F,0x0483,0x0484]
d = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
w = sys.stdout.write
def apc(c, p=''): w(f"\x1b_G{c};{p}\x1b\\" if p else f"\x1b_G{c}\x1b\\")
def tx(i, f):
    b = base64.standard_b64encode(open(f, 'rb').read()).decode(); ch = [b[n:n+4096] for n in range(0, len(b), 4096)]
    for n, c in enumerate(ch):
        m = 1 if n < len(ch) - 1 else 0
        apc(f"a=t,f=100,i={i},q=2,m={m}" if n == 0 else f"m={m}", c)
def grid(i, c, r):
    apc(f"a=p,U=1,i={i},c={c},r={r},q=2")
    for y in range(r):
        w(f"\x1b[38;2;0;0;{i}m\x1b[48;2;70;70;70m" + ''.join('\U0010EEEE' + chr(D[y]) + chr(D[x]) for x in range(c)) + "\x1b[0m\r\n")
w("square in 30x8, wide in 10x14\r\n")
tx(10, f"{d}/square.png"); grid(10, 30, 8); w("\r\n")
tx(11, f"{d}/wide.png"); grid(11, 10, 14)
sys.stdout.flush(); time.sleep(8)
