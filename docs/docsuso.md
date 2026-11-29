
---

### ARCHIVO 3: `docs/uso.md`

```markdown
# Guía de uso

## Números helicoidales H9

Los números helicoidales se representan como `x = 9^a · φ9^b · π9^c · T9^d · e9^e`.

```python
from base9 import H9

x = H9(a=2, b=1)
y = H9(a=1, c=1)

print(x * y)
print(x + y)
print(x.a_float())