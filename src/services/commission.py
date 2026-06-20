# filepath: src/services/commission.py

"""The platform commission — OFF-THE-TOP (settlement-engine design).

On a payout the Jumper is credited the gross `you_earn`, then charged a
commission of `gross × rate`; the Jumper nets `gross − commission`. The platform
takes no separate account — its revenue is the running Σ(COMMISSION rows). The
rate is per-task (stamped at funding, services.funding) so a rate change applies
only to tasks funded afterward.

Isolated here on purpose: switching models later (net split, flat fee, tiered)
is a change to this one function + how settlement composes the ledger rows, not a
schema migration. See the settlement-engine finding's commission section.
"""

from decimal import ROUND_HALF_UP, Decimal

# Quantize to 9 decimal places — TON's nanoton, matching Payment.amount's
# Numeric(30, 9). Exact money math; never float.
_NANO = Decimal("0.000000001")


def commission_for(gross, rate) -> Decimal:
    """The off-the-top commission on a `gross` payout at `rate` (a fraction, e.g.
    Decimal('0.05') = 5%). Returns Decimal(0) for a zero/negative rate. str()
    coercion guards against a float carrying rounding in. For rate ≤ 1 the
    commission is ≤ gross, so the Jumper's net is never negative."""
    g = Decimal(str(gross))
    r = Decimal(str(rate))
    if r <= 0:
        return Decimal(0)
    return (g * r).quantize(_NANO, rounding=ROUND_HALF_UP)
