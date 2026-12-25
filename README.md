# Gaussian Splat Photos

[![A 1908 cotton mill photograph with depth: the view shifts from side to side as if seen through a window](cover.gif)](https://saetbyeolk.com/photo-window/)

Old photographs turned into 3D Gaussian splats with Apple's SHARP model. Move your head and the screen works like a window into them.

**[Open it](https://saetbyeolk.com/photo-window/)**

## How it works

- SHARP turns one photograph into about 1.2 million 3D splats.
- The screen is a fixed window. Every frame, the view through it is cut again from where your eye is (off-axis projection).
- The eye follows the pointer, the tilt of a phone, or your head through the camera. Head tracking is off until you turn it on, and camera frames stay in the browser.
- Hold the pointer down to see the flat photograph again.
- Every ten seconds a band of light passes through the depth. It is a shader that runs on every splat.

## Run it

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. There is nothing to build.

## Add a photograph

1. Run [SHARP](https://github.com/apple/ml-sharp) on it to get a `.ply`.
2. Pack it: `python3 tools/ply2spz.py photo.ply` (needs numpy). A 66 MB file becomes about 15 MB.
3. Put the `.spz` in `photos/splats/` and add a line to `photos/photos.json`.

## Photographs

- Bandit's Roost, Jacob Riis, 1888
- The Terminal, Alfred Stieglitz, 1893
- Manhattan Bridge under construction, 1909
- Sadie Pfeifer, Lancaster Cotton Mills, Lewis W. Hine, 1908
- Shrimp pickers, Peerless Oyster Co., Lewis W. Hine, 1911

## Built with

three.js, [Spark](https://sparkjs.dev), MediaPipe and SHARP. The SHARP model is licensed by Apple for non-commercial research only, so the splats here are not for commercial use.
