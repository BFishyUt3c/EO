"""
Implementación del Bloom Filter en Python
Replica la lógica del código C++ original
"""


class BloomFilter:
    """
    Clase que implementa un Bloom Filter para URLs maliciosas.
    Utiliza un vector de booleanos para almacenar los bits y múltiples funciones hash
    simuladas para verificar la pertenencia de un elemento.
    """
    
    def __init__(self, m: int, k: int):
        """
        Constructor
        m: tamaño del filtro (número de bits)
        k: número de funciones hash a utilizar
        """
        self.m = m
        self.k = k
        self.bit_array = [False] * m  # Inicializamos todos los bits en False (0)
    
    def insert(self, url: str) -> None:
        """
        Inserta una URL en el Bloom Filter.
        url: la cadena que representa la URL a insertar.
        """
        indices = self._get_hash_indices(url)
        for index in indices:
            self.bit_array[index] = True
    
    def possibly_contains(self, url: str) -> bool:
        """
        Verifica si una URL posiblemente está en el conjunto.
        Retorna True si la URL podría estar (posible falso positivo).
        Retorna False si la URL definitivamente NO está.
        """
        indices = self._get_hash_indices(url)
        for index in indices:
            if not self.bit_array[index]:
                return False  # Si un bit es 0, el elemento seguro no está.
        return True  # Todos los bits son 1, el elemento podría estar.
    
    def _get_hash_indices(self, url: str) -> list:
        """
        Genera k índices usando double hashing.
        h_i(x) = (h1(x) + i * h2(x)) % m
        Esto evita tener que calcular k hashes costosos diferentes.
        """
        indices = []
        
        # Hash 1: hash estándar de Python
        h1 = hash(url)
        
        # Hash 2: Una variación simple para obtener un segundo valor
        # pseudo-independiente usando shift-xor
        h2 = h1 ^ (h1 >> 16)
        
        for i in range(self.k):
            # Fórmula de double hashing
            combined_hash = h1 + i * h2
            indices.append(combined_hash % self.m)
        
        return indices
    
    def get_size(self) -> int:
        """Retorna el tamaño del filtro (m)"""
        return self.m
    
    def get_hash_count(self) -> int:
        """Retorna el número de funciones hash (k)"""
        return self.k
    
    def get_stats(self) -> dict:
        """Retorna estadísticas del filtro"""
        bits_set = sum(1 for bit in self.bit_array if bit)
        return {
            'size': self.m,
            'hash_count': self.k,
            'bits_set': bits_set,
            'bits_unset': self.m - bits_set,
            'fill_percentage': (bits_set / self.m * 100) if self.m > 0 else 0
        }

