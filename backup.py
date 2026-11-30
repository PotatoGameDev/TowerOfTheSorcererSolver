# Copies every TSW save slot into this folder with a descriptive name (skips identical copies).
import struct, os, shutil, time, glob, hashlib
SRC = os.path.expandvars(r"%LOCALAPPDATA%\VirtualStore\Program Files (x86)\Tower of the Sorcerer\Savedat")
DST = os.path.dirname(os.path.abspath(__file__))
have = {hashlib.md5(open(p, 'rb').read()).hexdigest() for p in glob.glob(os.path.join(DST, '*.dat'))}
for f in sorted(glob.glob(os.path.join(SRC, 'save*.dat'))):
    b = open(f, 'rb').read()
    if hashlib.md5(b).hexdigest() in have: continue
    v = struct.unpack('<12i', b[6273:6273 + 48])
    ts = time.strftime('%m%d-%H%M', time.localtime(os.path.getmtime(f)))
    slot = os.path.basename(f)[:-4]
    name = f"{ts}_{slot}_F{v[4]}_HP{v[0]}_A{v[1]}_D{v[2]}_G{v[3]}_Y{v[8]}.dat"
    shutil.copy2(f, os.path.join(DST, name)); print('backed up', name)
