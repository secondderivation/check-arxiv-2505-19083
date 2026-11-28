# Selected implementation excerpts

Verbatim functions from the two project implementations, provided for inspection. The complete programs and their inputs are outside this documentary edition.

## A · E_lcdm

Source file SHA-256 `b1ddfeea3748703a8a7e387cb2e013e355350edb8fac2ba00e909ffdf1d98d21`.

```python
def E_lcdm(z, om=OM):
    z = np.asarray(z, float)
    return np.sqrt(om * (1 + z) ** 3 + 1 - om)
```

## B · expansion

Source file SHA-256 `a5a391915c64eb2b7746f5cba2c84e4df9483e34f180d75796d3e7e189dc3578`.

```python
def expansion(z, om=O, rad=0.):
    return np.sqrt(1+om*((1+z)**3-1)+rad*((1+z)**4-1))
```
