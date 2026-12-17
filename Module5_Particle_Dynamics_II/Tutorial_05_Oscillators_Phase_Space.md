# Tutorial 05: Oscillators, Phase Space, and Damping

Work through these five questions before starting Labs 21–26:

1. **SHM Energy Check:** Show analytically that total mechanical energy $E = \frac{1}{2}kA^2$ stays constant over time, and find the displacement $x / A$ where kinetic and potential energies are equal.
2. **Parallel Springs:** Derive the angular frequency $\omega$ and period $T$ for a $2\text{ kg}$ mass attached to parallel springs $k_1 = 100\text{ N/m}$ and $k_2 = 200\text{ N/m}$.
3. **Why Forward Euler Drifts:** Explain why standard Forward Euler causes artificial energy growth in SHM, whereas **Euler-Cromer** (updating $v_{n+1}$ before $x_{n+1}$) keeps the orbit bounded.
4. **Damping & Drag:** For $m\ddot{x} + b\dot{x} + kx = 0$, write the conditions separating underdamped, critically damped, and overdamped motion, and classify $m=2\text{ kg}, k=50\text{ N/m}, b=0.5\text{ Ns/m}$. Also sketch a flowchart to simulate a body falling under linear drag $F = -bv$.
5. **Coupled Oscillator & SHM Function:** Write the equations of motion for two equal masses $m$ joined by three equal springs $k$, find their two normal-mode frequencies, and write a short Python function returning SHM velocity $v(t)$ and acceleration $a(t)$.
