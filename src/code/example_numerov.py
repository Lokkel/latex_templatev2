"""
Example Python script for physics calculations
This demonstrates numerical methods commonly used in physics
"""

import numpy as np
import matplotlib.pyplot as plt

def schrodinger_1d_numerov(V, x, E, m=1, hbar=1):
    """
    Solve 1D Schrödinger equation using Numerov method
    
    Parameters:
    -----------
    V : array_like
        Potential energy at each point
    x : array_like
        Spatial grid points
    E : float
        Energy eigenvalue to test
    m : float
        Particle mass (default: 1)
    hbar : float
        Reduced Planck constant (default: 1)
    
    Returns:
    --------
    psi : ndarray
        Wave function solution
    """
    n = len(x)
    dx = x[1] - x[0]
    psi = np.zeros(n)
    
    # Initial conditions
    psi[0] = 0
    psi[1] = 1e-5
    
    # k^2(x) = 2m(E - V(x))/hbar^2
    k2 = 2 * m * (E - V) / hbar**2
    
    # Numerov algorithm
    for i in range(1, n-1):
        psi[i+1] = (2*psi[i]*(1 - 5*dx**2*k2[i]/12) - 
                   psi[i-1]*(1 + dx**2*k2[i-1]/12)) / (1 + dx**2*k2[i+1]/12)
    
    # Normalize
    norm = np.sqrt(np.trapz(psi**2, x))
    if norm > 0:
        psi /= norm
    
    return psi

def harmonic_oscillator_potential(x, omega=1, m=1):
    """Harmonic oscillator potential V = (1/2)mω²x²"""
    return 0.5 * m * omega**2 * x**2

if __name__ == "__main__":
    # Setup grid
    x = np.linspace(-5, 5, 1000)
    omega = 1
    V = harmonic_oscillator_potential(x, omega)
    
    # Solve for first few energy levels
    # E_n = (n + 1/2)ħω for harmonic oscillator
    energies = [(n + 0.5) * omega for n in range(4)]
    
    plt.figure(figsize=(10, 6))
    plt.plot(x, V, 'k--', label='Potential', linewidth=2)
    
    for n, E in enumerate(energies):
        psi = schrodinger_1d_numerov(V, x, E)
        # Shift and scale for visualization
        plt.plot(x, E + psi*0.5, label=f'n={n}, E={E:.1f}')
    
    plt.xlabel('Position x')
    plt.ylabel('Energy / Wave function')
    plt.title('Quantum Harmonic Oscillator')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('../figures/harmonic_oscillator.pdf')
    print("Plot saved to figures/harmonic_oscillator.pdf")
