# Tutorial 05 – Oscillatory Systems & Phase Space Algorithms

Complete before Labs 21–26:

1. **SHM Phase & Energy:** Prove analytically that total mechanical energy $E = \frac{1}{2}kA^2$ is time-independent and find the displacement $x/A$ where $K = U$.
2. **Parallel Springs:** Derive $\omega$ and $T$ for mass $m = 2\text{ kg}$ attached to parallel springs $k_1 = 100\text{ N/m}, k_2 = 200\text{ N/m}$.
3. **Euler Instability:** Explain why explicit forward Euler causes artificial energy growth in SHM, whereas **Euler-Cromer** (`v_{n+1}` updated before `x_{n+1}`) preserves bounded energy.
4. **Damping Regimes & Air Drag:** Given $m\ddot{x} + b\dot{x} + kx = 0$, state the discriminant conditions for underdamped, critically damped, and overdamped motion; classify $m=2\text{ kg}, k=50\text{ N/m}, b=0.5\text{ Ns/m}$. Write a short flowchart to simulate a body falling under linear air resistance $F = -bv$.
5. **Coupled Oscillator & SHM Script:** Write the equations of motion for two equal masses $m$ coupled by three equal springs $k$, find the two normal-mode frequencies, and write a Python function returning SHM velocity $v(t)$ and acceleration $a(t)$ over one period.
