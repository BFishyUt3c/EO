# 🔍 Comparación: C++ vs Python - Mismo Algoritmo

## Algoritmo: Double Hashing

Ambas implementaciones usan **exactamente el mismo algoritmo**:

```
h_i(x) = (h1(x) + i * h2(x)) % m
```

Donde:
- `h1(x)` = hash principal de la URL
- `h2(x)` = h1(x) ^ (h1(x) >> 16)  (shift-xor)
- `i` = índice de la función hash (0 a k-1)
- `m` = tamaño del filtro

## Código C++ (Original)

```cpp
size_t h1 = std::hash<std::string>{}(url);
size_t h2 = h1 ^ (h1 >> 16);
for (size_t i = 0; i < k; ++i) {
    size_t combinedHash = h1 + i * h2;
    indices.push_back(combinedHash % m);
}
```

## Código Python (Interfaz Web)

```python
h1 = hash(url)
h2 = h1 ^ (h1 >> 16)
for i in range(self.k):
    combined_hash = h1 + i * h2
    indices.append(combined_hash % self.m)
```

## ⚠️ Diferencia Importante

**Los valores de hash pueden diferir** porque:
- C++ usa `std::hash<std::string>` (implementación específica del compilador)
- Python usa `hash()` (implementación de CPython)

**PERO:** El algoritmo es idéntico, solo cambia la función hash base.

## ✅ Conclusión

- **Mismo algoritmo**: ✅
- **Misma lógica**: ✅
- **Mismos resultados conceptuales**: ✅
- **Mismos valores de hash**: ❌ (depende de la implementación)

Para una exposición, esto es **perfectamente válido** porque demuestra el mismo concepto.

