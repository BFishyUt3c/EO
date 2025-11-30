cmake_minimum_required(VERSION 3.17)
project(bloom_filter)

set(CMAKE_CXX_STANDARD 17)

# Ejecutable principal (para pruebas)
add_executable(bloom_filter src/main.cpp src/BloomFilter.cpp src/BloomFilter.h)

# Servicio para la interfaz web (usa el código C++ real)
add_executable(bloom_service src/bloom_service.cpp src/BloomFilter.cpp src/BloomFilter.h)
