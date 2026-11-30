import sys, os, glob
from PIL import Image, ImageDraw
SAVES = os.path.expandvars(r"%LOCALAPPDATA%\VirtualStore\Program Files (x86)\Tower of the Sorcerer\Savedat")
b = open(os.path.join(SAVES, f'save{sys.argv[1]}.dat'), 'rb').read()
floors = [int(x) for x in sys.argv[2].split(',')]; out = sys.argv[3]
sh = Image.open(r'C:\Program Files (x86)\Tower of the Sorcerer\Data\Chtable.oz').convert('RGB')
W = Image.new('RGB', (len(floors)*362, 372), 'white'); d = ImageDraw.Draw(W)
for k, f in enumerate(floors):
    for p in range(121):
        c = b[2+f*123+p]; i = max(0, c-1)
        W.paste(sh.crop(((i%11)*32, (i//11)*32, (i%11)*32+32, (i//11)*32+32)), (k*362+(p%11)*32, 20+(p//11)*32))
        if c in (9, 10): d.rectangle((k*362+(p%11)*32, 20+(p//11)*32, k*362+(p%11)*32+31, 20+(p//11)*32+31), outline=(255,255,0) if c == 9 else (0,255,255), width=3)
    d.text((k*362, 3), f'floor {f}', fill='black')
W.save(out)
