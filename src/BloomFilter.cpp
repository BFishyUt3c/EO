#include "BloomFilter.h"
#include <cmath>
#include <functional>
#include <fstream>
#include <cstdint>

// Constructor: Inicializa el array de bits y guarda los parámetros m y k.
BloomFilter::BloomFilter(size_t m, size_t k) : m(m), k(k) {
  bitArray.resize(m, false); // Inicializamos todos los bits en falso (0)
}

// Inserta una URL marcando los bits correspondientes en true.
void BloomFilter::insert(const std::string &url) {
  std::vector<size_t> indices = getHashIndices(url);
  for (size_t index : indices) {
    bitArray[index] = true;
  }
}

// Verifica si una URL está en el filtro.
// Si todos los bits correspondientes están en true, retorna true (posiblemente
// contiene). Si al menos un bit está en false, retorna false (definitivamente
// no contiene).
bool BloomFilter::possiblyContains(const std::string &url) const {
  std::vector<size_t> indices = getHashIndices(url);
  for (size_t index : indices) {
    if (!bitArray[index]) {
      return false; // Si un bit es 0, el elemento seguro no está.
    }
  }
  return true; // Todos los bits son 1, el elemento podría estar.
}

// Genera k índices usando double hashing.
// h_i(x) = (h1(x) + i * h2(x)) % m
// Esto evita tener que calcular k hashes costosos diferentes.
std::vector<size_t> BloomFilter::getHashIndices(const std::string &url) const {
  std::vector<size_t> indices;
  indices.reserve(k);

  // Hash 1: std::hash estándar
  size_t h1 = std::hash<std::string>{}(url);

  // Hash 2: Una variación simple para obtener un segundo valor
  // pseudo-independiente. Podemos usar otro algoritmo o simplemente manipular
  // h1. Aquí usaremos una segunda pasada con un "salt" simple o un algoritmo
  // ligero. Para simplicidad y eficiencia, haremos un hash de la longitud + el
  // primer caracter + h1.
  size_t h2 = h1 ^ (h1 >> 16); // Un simple shift-xor como segundo componente

  for (size_t i = 0; i < k; ++i) {
    // Fórmula de double hashing
    size_t combinedHash = h1 + i * h2;
    indices.push_back(combinedHash % m);
  }

  return indices;
}

// Guardar el estado del filtro en un archivo
bool BloomFilter::saveToFile(const std::string& filename) const {
  std::ofstream file(filename, std::ios::binary);
  if (!file.is_open()) {
    return false;
  }
  
  // Escribir parámetros m y k
  file.write(reinterpret_cast<const char*>(&m), sizeof(m));
  file.write(reinterpret_cast<const char*>(&k), sizeof(k));
  
  // Escribir el array de bits
  // std::vector<bool> es especial, necesitamos convertirlo
  size_t numBytes = (m + 7) / 8; // Redondear hacia arriba
  std::vector<uint8_t> bytes(numBytes, 0);
  
  for (size_t i = 0; i < m; ++i) {
    if (bitArray[i]) {
      bytes[i / 8] |= (1 << (i % 8));
    }
  }
  
  file.write(reinterpret_cast<const char*>(bytes.data()), numBytes);
  file.close();
  return true;
}

// Cargar el estado del filtro desde un archivo
bool BloomFilter::loadFromFile(const std::string& filename) {
  std::ifstream file(filename, std::ios::binary);
  if (!file.is_open()) {
    return false;
  }
  
  // Leer parámetros m y k
  size_t file_m, file_k;
  file.read(reinterpret_cast<char*>(&file_m), sizeof(file_m));
  file.read(reinterpret_cast<char*>(&file_k), sizeof(file_k));
  
  // Verificar que coincidan
  if (file_m != m || file_k != k) {
    file.close();
    return false;
  }
  
  // Leer el array de bits
  size_t numBytes = (m + 7) / 8;
  std::vector<uint8_t> bytes(numBytes);
  file.read(reinterpret_cast<char*>(bytes.data()), numBytes);
  
  // Convertir bytes a bits
  bitArray.clear();
  bitArray.resize(m, false);
  for (size_t i = 0; i < m; ++i) {
    if (bytes[i / 8] & (1 << (i % 8))) {
      bitArray[i] = true;
    }
  }
  
  file.close();
  return true;
}

// Contar bits activos
size_t BloomFilter::getBitsSet() const {
  size_t count = 0;
  for (bool bit : bitArray) {
    if (bit) count++;
  }
  return count;
}

// Obtener porcentaje de llenado
double BloomFilter::getFillPercentage() const {
  if (m == 0) return 0.0;
  return (static_cast<double>(getBitsSet()) / m) * 100.0;
}