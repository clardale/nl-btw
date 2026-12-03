"""Nederlandse btw: bedragen met Decimal, afronding op hele centen (half omhoog)."""
from decimal import ROUND_HALF_UP, Decimal

TARIEVEN = {"hoog": Decimal("21"), "laag": Decimal("9"), "nul": Decimal("0")}
KOR_DREMPEL = 20000  # omzet per jaar, kleineianregeling


def _cent(x: Decimal) -> Decimal:
    return x.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _perc(tarief) -> Decimal:
    if isinstance(tarief, str) and tarief in TARIEVEN:
        return TARIEVEN[tarief]
    p = Decimal(str(tarief))
    if p < 0:
        raise ValueError("tarief mag niet negatief zijn")
    return p


def btw(excl, tarief="hoog") -> Decimal:
    """Btw over een bedrag exclusief btw."""
    return _cent(Decimal(str(excl)) * _perc(tarief) / 100)


def incl(excl, tarief="hoog") -> Decimal:
    """Bedrag inclusief btw, uit een bedrag exclusief."""
    e = Decimal(str(excl))
    return _cent(e) + btw(e, tarief)


def excl(incl_bedrag, tarief="hoog") -> Decimal:
    """Bedrag exclusief btw, uit een bedrag inclusief."""
    return _cent(Decimal(str(incl_bedrag)) * 100 / (100 + _perc(tarief)))


def btw_uit_incl(incl_bedrag, tarief="hoog") -> Decimal:
    """De btw die in een bedrag inclusief btw zit."""
    return _cent(Decimal(str(incl_bedrag))) - excl(incl_bedrag, tarief)
