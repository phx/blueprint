"""P02 witnesses for SOURCE_RESULTS.md. A passing negative case refutes an implication.

SymPy computes exact certificates. Code comparisons use small dyadics,
stored anchor values, or explicit relative tolerances for inexact ratios.
"""

import numpy as np
import pytest
import sympy as sp

from core import formulas
from core.field import UnifiedField
from core.physics_constants import G, M_P
from core.utils import propagate_errors


HALF = sp.Rational(1, 2)
RATIO_RTOL = 8 * np.finfo(float).eps


def test_a01_recursive_closure_can_miss_an_entire_direction():
    e0, e1, missing = sp.eye(3).columnspace()
    t = HALF * sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    assert t * e0 == HALF * e1 and t * e1 == HALF * e0
    orbit = sp.Matrix.hstack(e0, e1)
    assert orbit.rank() == 2
    assert orbit.H * missing == sp.zeros(2, 1)
    assert orbit * orbit.H == sp.eye(3) - missing * missing.H


def test_a01_full_rank_is_not_parseval_but_dual_reconstructs():
    # The first block of the infinite example. Columns are the unscaled modes.
    basis = sp.Matrix([[1, 1], [0, sp.I]])
    assert basis.det() == sp.I
    frame = basis * sp.diag(1, HALF) * basis.H
    assert frame == HALF * sp.Matrix([[3, -sp.I], [sp.I, 1]])
    assert frame != sp.eye(2)
    dual = basis * (basis.H * basis).inv()
    assert basis * dual.H == sp.eye(2)
    rows = np.array(basis.T, dtype=complex)
    np.testing.assert_array_equal(formulas.resolution_identity(rows), np.array(frame, dtype=complex))
    orthogonal = np.array([[1, 1j], [2, -2j]])
    np.testing.assert_array_equal(formulas.resolution_identity(orthogonal), np.eye(2))


def test_a02_geometric_tail_and_integrable_phase_control():
    n = sp.Symbol("n", integer=True, nonnegative=True)
    # Constant level 3 on [0,1], dimensionless phase pi/2. Equality in (17).
    tail = sp.summation(3 * sp.exp(sp.I * sp.pi / 2) * HALF**n, (n, 4, sp.oo))
    assert tail == 3 * sp.I / 8
    assert formulas.convergence_tail_bound(3, 0.5, 4) == float(abs(tail))
    levels = np.full((4, 2), 3)
    integral = formulas.unified_field_expansion(levels, np.zeros(2), 0.5, dx=0.5)
    assert integral == 5.625


def test_a02_complex_phase_can_destroy_integrability_on_a_finite_interval():
    x = sp.Symbol("x", positive=True)
    phase = sp.I * sp.log(x)
    assert sp.integrate(1, (x, 0, 1)) == 1
    assert sp.exp(sp.I * phase) == 1 / x
    assert sp.integrate(sp.exp(sp.I * phase), (x, 0, 1)) == sp.oo


def test_a02_integrable_levels_can_lose_mass_under_l2_convergence():
    # u_n = 4^-n on [0,4^n), zero elsewhere. Use disjoint shells, not quadrature.
    edges = [0] + [4**n for n in range(6)]
    widths = sp.diag(*(b - a for a, b in zip(edges, edges[1:])))
    ones = sp.ones(6, 1)
    previous = partial = sp.zeros(6, 1)
    for n in range(6):
        u = sp.Matrix([sp.Rational(int(j <= n), 4**n) for j in range(6)])
        psi = 2**n * (u - previous)
        assert (psi.H * widths * psi)[0] == (1 if n == 0 else 3)
        partial += HALF**n * psi
        assert partial == u
        assert (partial.H * widths * partial)[0] == HALF ** (2 * n)
        assert (ones.T * widths * partial)[0] == 1
        previous = u


def test_a04_one_state_trace_is_not_channel_completeness():
    p, q = sp.diag(1, 0), sp.diag(0, 1)
    assert p.H * p == sp.eye(2) - q
    assert (p * p * p.H).trace() == 1
    assert (p * q * p.H).trace() == 0
    assert p.H * p + q.H * q == sp.eye(2)
    rho = HALF * sp.Matrix([[1, sp.I], [-sp.I, 1]])
    dephased = p * rho * p.H + q * rho * q.H
    assert dephased == HALF * sp.eye(2)
    # A traceless correction, not an added channel output.
    mixed = rho + HALF * (dephased - rho)
    assert mixed.trace() == 1 and mixed.det() == sp.Rational(3, 16)
    assert mixed.is_positive_definite
    kraus = [k / sp.sqrt(2) for k in (sp.eye(2), p, q)]
    assert sum((k.H * k for k in kraus), sp.zeros(2)) == sp.eye(2)
    assert sum((k * rho * k.H for k in kraus), sp.zeros(2)) == mixed


def test_a04_additive_identity_channels_overcount_trace():
    n = sp.Symbol("n", integer=True, positive=True)
    rho = sp.diag(1, 0)
    limit = rho + sp.summation(HALF**n, (n, 1, sp.oo)) * rho
    assert limit.trace() == 2 and limit.is_positive_semidefinite
    initial = np.diag([1, 0])
    updated = formulas.measurement_update(initial, 0.5, [initial, initial])
    np.testing.assert_array_equal(updated, np.diag([1.75, 0]))
    assert UnifiedField().compute_decoherence_trace(updated).value == 1.75


def test_a04_trace_neither_guarantees_positivity_nor_complete_positivity():
    rho = sp.diag(1, 0)
    correction = 2 * rho - sp.eye(2) * rho.trace()
    bad = rho + HALF * correction
    assert bad.trace() == 1 and bad.det() == -sp.Rational(3, 4)
    # Apply identity tensor transpose to the Bell projector in matrix units.
    bell = sp.Matrix([1, 0, 0, 1])
    entangled = HALF * bell * bell.H
    assert entangled.trace() == 1 and entangled.is_positive_semidefinite
    partial = sp.Matrix(4, 4, lambda i, j: entangled[2 * (i // 2) + j % 2, 2 * (j // 2) + i % 2])
    singlet = sp.Matrix([0, 1, -1, 0])
    assert partial.trace() == 1 and partial * singlet == -HALF * singlet


def test_a05_shift_on_finitely_supported_vectors_and_fixed_complement():
    # Include the outgoing coordinate; truncating the last column loses norm.
    embedding = sp.eye(5)[:, :4]
    shift = HALF * sp.eye(5)[:, 1:]
    assert shift.H * shift == sp.eye(4) / 4
    assert (embedding - shift).nullspace() == []
    x = sp.ones(4, 1)
    residual = (embedding - shift) * x
    assert residual == HALF * sp.Matrix([2, 1, 1, 1, -1])
    assert residual.dot(residual) == 2 > x.dot(x) / 4
    # The same recursion on a proper cyclic subspace leaves a free direction.
    t = sp.Matrix([[0, HALF, 0], [HALF, 0, 0], [0, 0, 1]])
    e0, e1, fixed = sp.eye(3).columnspace()
    assert t * e0 == HALF * e1 and t * e1 == HALF * e0
    assert (t - sp.eye(3)).nullspace() == [fixed]


def test_a06_area_ratio_does_not_fix_entropy_coefficient():
    # A=L^2, l_P=1, n=1, alpha=1/2. Both choices scale quadratically.
    counts = [length**2 / (1 + HALF) for length in (1, 2)]
    assert counts[1] / counts[0] == 4
    for area, count in zip((1, 4), counts):
        bound = sp.Rational(area, 4)
        assert count / 4 < bound < count
        assert sp.Rational(3, 8) * count == bound


def test_a06_proxy_is_not_normalized_entropy_or_rank():
    weights = [HALF, HALF**2]
    z = sum(weights)
    proxy = -sum(w * sp.log(w) for w in weights)
    probabilities = [w / z for w in weights]
    entropy = -sum(p * sp.log(p) for p in probabilities)
    assert z == sp.Rational(3, 4) and sum(probabilities) == 1
    assert sp.expand_log(proxy) == sp.log(2)
    assert sp.expand_log(entropy - proxy / z - sp.log(z)) == 0
    assert sp.simplify(sp.exp(3 * (entropy - proxy))) == sp.Rational(27, 32)
    assert 4 + z == sp.Rational(19, 4)
    assert UnifiedField(alpha=0.5).compute_framework_dimension(2).value == 4.75


def test_a06_one_state_does_not_bound_ambient_dimension():
    # Same 1024-dimensional space. Omit zero weights using 0 log 0 = 0.
    d = 1024
    pure = [1] + [0] * (d - 1)
    mixed = [sp.Rational(1, d)] * d
    assert sum(pure) == sum(mixed) == 1
    assert -sum(p * sp.log(p) for p in pure if p) == 0
    assert sp.expand_log(-sum(p * sp.log(p) for p in mixed)) == 10 * sp.log(2)


def test_a07_converging_corrections_need_not_unify_or_define_a_flow():
    n = sp.Symbol("n", integer=True, positive=True)
    assert sp.summation(3 * HALF**n, (n, 1, sp.oo)) == 3
    # Zero corrections preserve the initial gaps; convergence alone says nothing about (29).
    couplings = [formulas.recursive_coupling(g, 0.5, [0, 0]) for g in (1, 2, 3)]
    assert formulas.coupling_spread(couplings) == 2
    # A bounded scale-independent correction violates the identity scale.
    assert formulas.recursive_coupling(1, 0.5, [2]) == 2
    at_gut = UnifiedField().compute_couplings(2.1e16)
    assert [at_gut[key].value for key in ("g1", "g2", "g3")] == [0.7] * 3


def test_a07_positive_products_can_diverge_collapse_or_reverse_order():
    # alpha^k h_k = 1, -1/2, or -2^-k/(2-2^-k), respectively.
    for depth in (1, 3, 8):
        growth = sp.prod(1 + HALF**k * 2**k for k in range(1, depth + 1))
        decay = sp.prod(1 - HALF**k * 2 ** (k - 1) for k in range(1, depth + 1))
        bounded = sp.prod(1 - HALF**k / (2 - HALF**k) for k in range(1, depth + 1))
        assert growth == 2**depth and decay == HALF**depth
        assert bounded == 1 / (2 - HALF**depth)
    # Only k=1 nonzero: convergent, positive, no distinguished species order.
    for terms, expected in [((2, 1, 0), [2, 1.5, 1]), ((0, 1, 2), [1, 1.5, 2])]:
        assert [formulas.mass_product(1, 0.5, [h]) for h in terms] == expected
    assert formulas.mass_product(1, 0.5, [-2]) == 0


def test_a07_moving_correction_prevents_uniform_truncation():
    # At integer parameter m only k=m contributes. Every fixed prefix eventually misses it.
    for m in (2, 5, 9):
        terms = [0] * (m - 1) + [2**m]
        assert formulas.recursive_coupling(0, 0.5, terms[:-1]) == 0
        assert formulas.recursive_coupling(0, 0.5, terms) == 1
        assert formulas.mass_product(1, 0.5, terms[:-1]) == 1
        assert formulas.mass_product(1, 0.5, terms) == 2


def test_a07_parameter_dependence_can_reverse_density_and_change_spectrum():
    # All remaining factors equal one. f_1(r)=r^4 defeats r^-2.
    increasing = [formulas.dark_matter_density(r, 0.5, [r**4]) for r in (1, 2)]
    decreasing = [formulas.dark_matter_density(r, 0.5, [1]) for r in (1, 2)]
    assert increasing == [1.5, 2.25] and decreasing == [1.5, 0.375]
    assert formulas.dark_matter_coupling(3, 2, 0.5) == 0.25
    # Exactly cube-related frequencies. Compare h_1(f)=f to h_1 constant.
    base_ratio = sp.Integer(8) ** sp.Rational(2, 3)
    assert base_ratio == 4
    assert base_ratio * (1 + 8 * HALF) / (1 + HALF) == sp.Rational(40, 3)
    for h, expected in (([1, 1], 4), ([1, 8], 40 / 3)):
        values = [formulas.gw_spectrum(f, 1, 1, 2 / 3, 0.5, [term]) for f, term in zip((1, 8), h)]
        assert values[1] / values[0] == pytest.approx(expected, rel=RATIO_RTOL, abs=0)


def test_a07_newton_comparison_needs_a_reference_and_code_supplies_one():
    ratio = 1 / ((1 + HALF) * (1 + HALF**2))
    assert ratio == sp.Rational(8, 15)
    # In units G=1: G_P=1 passes, 15/8 saturates, 2 violates strict (43).
    assert ratio < sp.Rational(15, 8) * ratio == 1 < 2 * ratio
    field = UnifiedField(alpha=0.5)
    for compute, base in ((field.compute_newton_constant, G), (field.compute_uv_cutoff, M_P)):
        assert compute(0).value == base > 0
        assert compute(2).value < compute(1).value < base
        # A few binary64 products/reciprocals and a division; no absolute floor for SI scales.
        assert compute(2).value / base == pytest.approx(8 / 15, rel=RATIO_RTOL, abs=0)


def test_a07_quadrature_is_not_the_correlated_sum_rule():
    assert propagate_errors([2.0, 1.0], [3.0, 4.0]).uncertainty == 5
    for sign, sigma in ((1, 7), (-1, 1)):
        correlation = np.array([[1, sign], [sign, 1]])
        assert propagate_errors([2.0, 1.0], [3.0, 4.0], correlation).uncertainty == sigma


def test_a07_internal_lifetime_is_not_reciprocal_channel_rate():
    years = 10**34
    rate_per_year = sp.Rational(16, 10**37)
    assert years * rate_per_year == sp.Rational(2, 125)
    anchors = formulas.gut_prediction_values()
    assert anchors["tau_p"] == float(years)
    assert anchors["Gamma_p_to_e_pi"] == float(rate_per_year)
