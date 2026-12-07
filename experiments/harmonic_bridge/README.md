# HB-ClV — Harmonic Bridge
Status: proposed module, 2026-12-06. Lucas: concept and direction; Val: initial specification. Preserve the supplied identifier HB-ClV without inventing an expansion.

## Purpose
Live guitar, keyboard or recorded audio → measured harmonic features → reproducible V8/E8 geometry → interactive visualizer and structured AI composition analysis. Inspiration: the user's supplied musical torus / folded pitch-grid screenshots from The Secret Pattern of Music; the precise construction in the video is not verified or copied.

## Mathematical baseline
Pitch p=12 log2(f/440)+69, pitch class p mod 12. Ordered n-voice pitch-class space is (R/12Z)^n; forgetting voice order gives the quotient by S_n. Reference: Dmitri Tymoczko, The Geometry of Musical Chords, Science 313 (2006), 72–74; https://collaborate.princeton.edu/en/publications/the-geometry-of-musical-chords/. A torus is a useful representation under specified equivalences, not a universal literal shape of sound.

For discrete pitch classes use weighted chroma c_j ≥ 0, normalized to sum 1 for nonempty frames. Define z_k=sum_j c_j exp(2πikj/12), k=1,2,3,4; embed as v=(Re z_1, Im z_1,...,Re z_4,Im z_4) in R^8. A transposition by t rotates each coordinate plane by 2πkt/12; inversion j→-j conjugates each coefficient. This is an engineered lossy embedding, not an E8 lattice isomorphism. Preserve original chroma, octave, note timing and raw spectral features separately. Generic transposition need not preserve E8.

E8 root set: 112 permutations of (±1,±1,0^6) plus 128 vectors (±1/2)^8 with even minus parity. Activation a_r=max(0,<r,v>)/sqrt(2); inversion of v swaps antipodal activations. Define root graph adjacency by inner product 1; optional diffusion via exp(-t L), L=I-A/56. Do not interpret graph diffusion as physical sound propagation. V8 integration waits for exact repository conventions; no implicit equivalence.

## Roadmap
- HB-001: synthetic chroma controls, exact root generation, equivariance checks, collision and retention census against full chroma.
- HB-002: local audio/MIDI capture, FFmpeg decoding, fundamental and overtone estimation; compare MIDI ground truth against polyphonic inference. Evaluate Basic Pitch and Essentia, licenses and runtime; no paid API required for proposed local mode.
- HB-003: computation-driven root projection and temporal animation, explicit projection legend, spectral amplitude and confidence, optional torus/voice-leading view.
- HB-004: separate physical cymatics lane: solve a specified wave equation and boundary conditions; compare measured nodal patterns only with calibrated experiments. No universal frequency-to-shape claim.
- HB-005: Dual² integration with opt-in microphone, local processing, explicit sharing of structured data, accessible controls and provenance. No assumption that a browser extension changes ChatGPT's audio modality.
- HB-006: FKC retention and alternative embedding baselines; compare against original chroma, ordinary Fourier features and Tonnetz/voice-leading distances before claiming improvement.

## Evidence gates
Synthetic controls: all 12 transpositions and inversion; 240 roots, degree 56, antipodal symmetry; zero-input handling; deterministic feature export. Audio tests: known chords, tuning offsets, overlapping notes, noise, latency and uncertainty. No generated geometry presented as measured cymatics. No novelty assertion. No private recordings committed. Independent review and certification pending.

Run initial control: python experiments/harmonic_bridge/verify.py
