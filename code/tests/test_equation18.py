"""Source audit A03. Exact statements are separate from binary64 outcomes."""
import numpy as np
import pytest
import sympy as sp

from core.errors import ValidationError
from core.self_replication import assess_update, equation18, generative_operator, raw_update, self_similarity


def test_review_false_acceptance_and_metric_consistency(monkeypatch):
    for f in [[4097, -4095], [4097, -4095]*2]:
        a = (2**24+1)/2**25
        for phase in [np.float32(0), 0.]:
            assert equation18(f, alpha=a, phase=phase).status != "valid"
    with pytest.raises(ValidationError):
        generative_operator([1,0,0], alpha=1e-8, phase=0, novelty=0)
    with pytest.raises(ValidationError):
        self_similarity([1.4e308]*3, [1.4e308]*3)
    monkeypatch.setattr("core.self_replication.normalize_like", lambda g,r: np.zeros_like(g))
    assert assess_update([1,0],[1,1]).status == "numerically_unresolved"


def test_a03_gradient_and_shift_cancel_direction():
    f, shifted, gradient = sp.Matrix([7,1]), sp.Matrix([1,7]), sp.Matrix([-5,-5])
    assert gradient.norm() == f.norm()
    assert shifted + sp.Rational(8,5)*gradient == -f
    assert equation18([7,1], alpha=.5, phase=0, eta=1, mu=1.6).status != "valid"


def test_a03_exact_orthogonality_and_raw_zero():
    x = sp.Matrix([[0, 1], [1, 0]])
    f = sp.Matrix([1, 2])
    a = sp.Rational(5, 9)
    g = (1 - a)*f + a*sp.exp(sp.I * sp.pi)*x*f
    assert g == sp.Matrix([-2, 1])/3
    child = f.norm()*g/g.norm()
    assert child == sp.Matrix([-2, 1])
    assert child.norm() == f.norm() == sp.sqrt(5)
    assert f.dot(child) == 0 and sp.Matrix.hstack(f, x*f).det() != 0
    assert (sp.eye(2) - x)*sp.ones(2, 1)/2 == sp.zeros(2, 1)

    step = equation18([1, 2], alpha=5/9, phase=np.pi, mu=0)
    np.testing.assert_allclose(step.raw, [-2/3, 1/3])
    np.testing.assert_allclose(step.child, [-2, 1])
    assert step.status in {"numerically_unresolved", "orthogonal_successor"}
    assert step.overlap <= step.tolerance
    assert equation18([1, 1], alpha=.5, phase=np.pi).status == "zero_raw_update"


def test_a03_legacy_domain():
    f = sp.Matrix([1, -1, 0])
    g = (f + 2*sp.Matrix([0, 1, -1]))/3
    assert g.norm() > 0 and f.dot(g) == 0
    with pytest.raises(ValidationError):
        generative_operator([1, -1, 0], alpha=2/3, phase=0, novelty=0)
    with pytest.raises(ValidationError):
        generative_operator([1, 2])


def test_decisions_and_precision():
    assert assess_update([0, 0], [1, 0]).status == "zero_parent"
    assert equation18([0, 0], alpha=.2, phase=0).status == "zero_parent"
    assert assess_update([1, 0], [0, 1]).status == "orthogonal_successor"
    assert assess_update([1, 0], [1j, 0]).status == "collinear_successor"
    assert assess_update([1, 0], [1, 1e-8]).status == "numerically_unresolved"
    assert equation18([1, 1], alpha=.5, phase=np.pi+1e-15).status == "numerically_unresolved"
    for f, g in [([1e-320, 0], [1, 0]), ([1, 0], [1e-320, 0])]:
        assert assess_update(f, g).status == "numerically_unresolved"
    for f, eta, mu in [([1e-320, 0], 0, 1), ([1, 1+1e-15], 1, 1),
                       ([10., 0], 1, 1e308)]:
        assert equation18(f, alpha=.6, phase=0, eta=eta, mu=mu).status == "numerically_unresolved"
    for scale in [1e-250, 1., 1e250]:
        step = equation18([scale, 0], alpha=.5, phase=0)
        assert step.status == "valid" and step.norm_error <= step.tolerance
        assert step.overlap == pytest.approx(2**-.5)
    for a in [1e-16, 1-1e-16]:
        assert equation18([1, 0], alpha=a, phase=0).status != "valid"


def test_gradient_is_rescaled_and_not_periodic():
    f = np.array([0, 1j, 4j])
    # Unit-spacing one-sided endpoints; cyclic translation only for shift.
    expected = .75*f + .25*np.array([4j, 0, 1j]) + .5j*np.sqrt(17/14)*np.array([1, 2, 3])
    np.testing.assert_allclose(raw_update(f, alpha=.25, phase=0, eta=1, mu=2), expected)
    np.testing.assert_allclose(raw_update([2, 2], alpha=.5, phase=0, eta=1), [2, 2])
    assert equation18(f, alpha=.25, phase=0, eta=1, mu=2).status == "valid"


def test_invalid_inputs():
    for args in [dict(alpha=0), dict(alpha=1), dict(phase=np.inf), dict(eta=-1),
                 dict(eta=2), dict(mu=-1), dict(mu=np.nan), dict(phase=1j)]:
        with pytest.raises(ValidationError):
            equation18([1, 2], **{"alpha": .5, "phase": 0, **args})
    for f in [[1], [0, np.inf], [[1, 2]]]:
        with pytest.raises(ValidationError):
            equation18(f, alpha=.1, phase=0)
    with pytest.raises(ValidationError):
        assess_update([1, 2], [1, 2, 3])
