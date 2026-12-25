# Packs a SHARP .ply (float32, 56 bytes a splat) into .spz (version 2: 24-bit positions, 8-bit everything else, gzipped).
import sys, gzip, struct, numpy as np
for src in sys.argv[1:]:
    b = open(src, 'rb').read(); i = b.index(b'end_header\n') + 11
    n = int(b[:i].split(b'element vertex ')[1].split(b'\n')[0])
    v = np.frombuffer(b, dtype='<f4', count=n * 14, offset=i).reshape(-1, 14)
    FB = 12
    p = np.round(v[:, 0:3].astype(np.float64) * (1 << FB)).astype(np.int64)
    assert np.abs(p).max() < (1 << 23), 'position out of range'
    p &= 0xFFFFFF
    pos = np.stack([(p >> s) & 0xFF for s in (0, 8, 16)], axis=-1).astype(np.uint8).reshape(n, 9)   # x,y,z each as 3 little-endian bytes
    alpha = np.clip(np.round(255 / (1 + np.exp(-v[:, 6].astype(np.float64)))), 0, 255).astype(np.uint8)
    col = np.clip(np.round((v[:, 3:6] * 0.15 + 0.5) * 255), 0, 255).astype(np.uint8)
    scl = np.clip(np.round((v[:, 7:10] + 10) * 16), 0, 255).astype(np.uint8)
    q = v[:, 10:14].astype(np.float64); q /= np.linalg.norm(q, axis=1, keepdims=True); q[q[:, 0] < 0] *= -1   # w, x, y, z with w >= 0
    rot = np.clip(np.round(q[:, 1:4] * 127.5 + 127.5), 0, 255).astype(np.uint8)
    head = struct.pack('<IIIBBBB', 0x5053474E, 2, n, 0, FB, 0, 0)
    out = src[:-4] + '.spz'
    open(out, 'wb').write(gzip.compress(head + pos.tobytes() + alpha.tobytes() + col.tobytes() + scl.tobytes() + rot.tobytes(), 9))
    import os; print(out, n, round(os.path.getsize(src) / 1e6, 1), 'MB ->', round(os.path.getsize(out) / 1e6, 1), 'MB')
