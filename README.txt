ESA 2026-27 UE24EC343AB3 - PES1UG24EC217
Symmetry class and gate-count law of the noisy Grover Floquet spectrum

Requirements: Python 3, numpy, matplotlib (figures), pillow.

Files
 fl.py, sym.py            core library: Floquet unitary G(delta), spacing ratio, momentum/reflection sectors
 grover_floquet_esa.py    helpers: special-state weight W, analysis, Y-rotation, random-matrix reference
 run_scan.py              r(delta), W(delta) scans   e.g. python run_scan.py full 4,5,6,7,8,9 8
                          (models: full, ringrand, local1; args: model, list of L, realisations)
 run_ring.py              symmetry-resolved uniform-ring scans   e.g. python run_ring.py 6,7,8,9,10 6 12
 run_y.py                 COE -> CUE test with Y rotation and RMT references
 analyse.py               delta_x (W = 1/2), power-law fits, table values
 figs.py                  regenerates Figures 1-4 into ./figs (needs scan_*.json, qq.npy)
 scan_*.json, gaps.json, rmt_ref.json   raw results used in the report
 report.tex               LaTeX source of the report (needs figs/ and the tables)

Run time: L=10 dense diagonalisation takes ~1-2 min per realisation set; L=11 only with run_ring.py (sector method).
Run from inside this folder: mkdir figs before figs.py.
