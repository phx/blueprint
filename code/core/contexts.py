"""Context managers for physics framework."""

from contextlib import contextmanager
from dataclasses import dataclass
import numpy as np
from typing import Generator, Optional, Tuple
from sympy import pi, sqrt, exp, I
from core.errors import PhysicsError
from core.types import FieldConfig, NumericValue, WaveFunction, Energy


@dataclass
class LorentzBoost:
    beta: float
    gamma: float

    def __iter__(self):
        yield self.beta
        yield self.gamma

    def transform(self, psi):
        if isinstance(psi, WaveFunction):
            transformed = WaveFunction(
                psi=psi.psi.copy(),
                grid=psi.grid.copy(),
                mass=psi.mass,
                quantum_numbers={**psi.quantum_numbers, 'lorentz_gamma': self.gamma}
            )
            return transformed
        return psi

@contextmanager
def gauge_phase(min_val: float = 0.0, max_val: float = 2*pi) -> Generator[float, None, None]:
    """
    Context manager for gauge phases.
    
    Provides a gauge phase value between min_val and max_val (default 0 to 2π).
    Ensures proper cleanup and phase validation.
    
    Args:
        min_val: Minimum phase value (default: 0)
        max_val: Maximum phase value (default: 2π)
        
    Yields:
        float: A valid gauge phase value
        
    Example:
        >>> with gauge_phase() as phase:
        ...     field.apply_gauge_transform(psi, phase)
    """
    try:
        # Generate a random phase in the valid range
        phase = min_val + (max_val - min_val) * np.random.random()
        
        # Ensure phase is in [0, 2π]
        phase = phase % (2*pi)
        
        yield phase
        
    finally:
        # Cleanup if needed
        pass 

@contextmanager
def lorentz_boost(min_velocity: float = -0.9, max_velocity: Optional[float] = None) -> Generator[LorentzBoost, None, None]:
    """
    Context manager for Lorentz boosts.
    
    Provides a velocity parameter and corresponding gamma factor for Lorentz transformations.
    Ensures proper validation and relativistic constraints.
    
    Args:
        min_velocity: Fixed beta in units of c, or the lower bound of a range.
        max_velocity: If supplied, sample between the two beta bounds.
            Convert SI speeds to beta at the caller, never by inspecting their value.
        
    Yields:
        tuple[float, float]: (beta, gamma) where:
            beta: velocity/c
            gamma: 1/sqrt(1 - beta^2)
            
    Raises:
        PhysicsError: If velocity would be superluminal
        
    Example:
        >>> with lorentz_boost() as (beta, gamma):
        ...     x_prime = gamma * (x - beta*c*t)
        ...     t_prime = gamma * (t - beta*x/c)
    """
    try:
        if max_velocity is None:
            beta = float(min_velocity)
        else:
            if not -1 < min_velocity <= max_velocity < 1:
                raise PhysicsError("Invalid beta interval")
            beta = min_velocity + (max_velocity - min_velocity) * np.random.random()
        
        # Validate velocity
        if not -1 < beta < 1:
            raise PhysicsError(f"Superluminal velocity: {beta}c")
            
        # Compute gamma factor
        gamma = float(1/sqrt(1 - beta**2))
        
        yield LorentzBoost(beta, gamma)
        
    finally:
        pass 

@contextmanager
def quantum_state(energy: float = 100.0, *, norm: float = 10.0) -> Generator[Tuple[WaveFunction, float], None, None]:
    """Create quantum state for testing.
    
    Args:
        energy: Energy in GeV
        norm: Normalization factor
        
    Returns:
        Tuple[WaveFunction, float]: (state, norm)
    """
    try:
        # Create simple gaussian wavepacket
        width = 1.0  # Width parameter
        
        # Create normalized wavefunction
        x_vals = np.linspace(-10, 10, 100)
        psi_vals = np.array([
            float(exp(-x**2/(2*width**2)))  # Standard gaussian
            for x in x_vals
        ])
        
        # Normalize
        dx = x_vals[1] - x_vals[0]
        norm_factor = np.sqrt(np.sum(np.abs(psi_vals)**2) * dx)
        psi_vals = psi_vals / norm_factor
        
        psi = WaveFunction(
            psi=psi_vals,
            grid=x_vals,
            mass=1.0,
            quantum_numbers={'E': Energy(energy)}
        )
        
        yield psi, norm
        
    finally:
        pass  # Cleanup if needed

@contextmanager 
def field_config(
    mass: float = 125.0,
    coupling: float = 0.1,
    dimension: int = 4
) -> Generator[FieldConfig, None, None]:
    """
    Context manager for field configurations.
    
    Provides validated field configuration parameters.
    
    Args:
        mass: Field mass in GeV (default: 125.0)
        coupling: Coupling constant (default: 0.1)
        dimension: Spacetime dimension (default: 4)
        
    Yields:
        FieldConfig: Validated field configuration
        
    Example:
        >>> with field_config(mass=125.0) as config:
        ...     field.compute_potential(config)
    """
    try:
        config = FieldConfig(
            mass=mass,
            coupling=coupling,
            dimension=dimension
        )
        yield config
    finally:
        pass

@contextmanager
def numeric_precision(
    rtol: float = 1e-8,
    atol: float = 1e-10,
    maxiter: int = 1000
) -> Generator[dict, None, None]:
    """
    Context manager for numerical precision settings.
    
    Provides consistent precision parameters across computations.
    
    Args:
        rtol: Relative tolerance (default: 1e-8)
        atol: Absolute tolerance (default: 1e-10)
        maxiter: Maximum iterations (default: 1000)
        
    Yields:
        dict: Precision parameters
        
    Example:
        >>> with numeric_precision(rtol=1e-6) as prec:
        ...     field.compute_integral(psi, **prec)
    """
    try:
        precision = {
            'rtol': NumericValue(rtol),
            'atol': NumericValue(atol),
            'maxiter': maxiter,
            'stability_threshold': rtol * 10
        }
        yield precision
    finally:
        pass
