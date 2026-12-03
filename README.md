# nl-btw

Nederlandse btw berekenen in Python, zonder afhankelijkheden: 21% (hoog), 9% (laag) en 0%,
van exclusief naar inclusief en terug, met `Decimal` en afronding op hele centen.

```python
from nl_btw import btw, incl, excl, btw_uit_incl

btw(1000)               # Decimal('210.00')
incl(1000)              # Decimal('1210.00')
excl(1210)              # Decimal('1000.00')
btw_uit_incl(109, "laag")   # Decimal('9.00')
```

Installeren: `pip install git+https://github.com/clardale/nl-btw`

Liever zonder code? Dezelfde berekening staat als rekenhulp op
[zzp.clardale.com/btw-berekenen](https://zzp.clardale.com/btw-berekenen) en als stukje om in je
eigen site te zetten op [zzp.clardale.com/widgets](https://zzp.clardale.com/widgets).
Meer voor zzp'ers: [zzp.clardale.com](https://zzp.clardale.com).

Licentie: MIT.
