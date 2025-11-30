"""
Wrapper para usar el Bloom Filter C++ real desde Python
Comunica con el servicio C++ bloom_service mediante stdin/stdout
"""

import subprocess
import os
import json
from pathlib import Path


class CppBloomFilter:
    """Wrapper para el Bloom Filter C++ real"""
    
    def __init__(self, m=500000, k=7, service_path=None):
        """
        Inicializa el wrapper del Bloom Filter C++
        
        Args:
            m: Tamaño del filtro en bits
            k: Número de funciones hash
            service_path: Ruta al ejecutable bloom_service (None = auto-detect)
        """
        self.m = m
        self.k = k
        
        # Buscar el ejecutable bloom_service
        if service_path is None:
            # Intentar diferentes rutas posibles
            possible_paths = [
                '../build/bloom_service',
                '../build/bloom_service.exe',
                'build/bloom_service',
                'build/bloom_service.exe',
                '../../build/bloom_service',
                '../../build/bloom_service.exe',
            ]
            
            for path in possible_paths:
                full_path = Path(__file__).parent.parent / path
                if full_path.exists():
                    service_path = str(full_path)
                    break
        
        if service_path is None or not os.path.exists(service_path):
            raise FileNotFoundError(
                f"No se encontró bloom_service. "
                f"Compila el proyecto C++ primero: cd build && cmake .. && make"
            )
        
        self.service_path = service_path
        self.process = None
        self._start_service()
        
        # Resetear con los parámetros dados
        self.reset(m, k)
    
    def _start_service(self):
        """Inicia el proceso del servicio C++"""
        try:
            self.process = subprocess.Popen(
                [self.service_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
        except Exception as e:
            raise RuntimeError(f"Error al iniciar bloom_service: {e}")
    
    def _send_command(self, command):
        """Envía un comando al servicio y retorna la respuesta"""
        if self.process is None or self.process.poll() is not None:
            # Proceso terminado, reiniciar
            self._start_service()
            self.reset(self.m, self.k)
        
        try:
            self.process.stdin.write(command + '\n')
            self.process.stdin.flush()
            
            # Leer respuesta (puede ser múltiples líneas)
            response_lines = []
            while True:
                line = self.process.stdout.readline()
                if not line:
                    break
                line = line.strip()
                if line:
                    response_lines.append(line)
                    # Si es un comando simple, solo esperamos una línea
                    if command.startswith(('INSERT', 'CHECK', 'RESET')):
                        if line.startswith(('OK', 'ERROR', 'TRUE', 'FALSE')):
                            break
                    elif command == 'STATS':
                        # STATS retorna múltiples líneas, esperamos 4
                        if len(response_lines) >= 4:
                            break
            
            return response_lines
        except Exception as e:
            raise RuntimeError(f"Error comunicándose con bloom_service: {e}")
    
    def insert(self, url):
        """Inserta una URL en el filtro"""
        response = self._send_command(f"INSERT {url}")
        if response and response[0] == "OK":
            return True
        elif response and response[0].startswith("ERROR"):
            raise ValueError(response[0])
        return False
    
    def possibly_contains(self, url):
        """Verifica si una URL está en el filtro"""
        response = self._send_command(f"CHECK {url}")
        if response and response[0] == "TRUE":
            return True
        elif response and response[0] == "FALSE":
            return False
        elif response and response[0].startswith("ERROR"):
            raise ValueError(response[0])
        return False
    
    def get_stats(self):
        """Obtiene estadísticas del filtro"""
        response = self._send_command("STATS")
        stats = {}
        
        for line in response:
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.lower()
                if key == 'size':
                    stats['size'] = int(value)
                elif key == 'hashes':
                    stats['hash_count'] = int(value)
                elif key == 'bits_set':
                    stats['bits_set'] = int(value)
                elif key == 'fill_percent':
                    stats['fill_percentage'] = float(value)
        
        stats['bits_unset'] = stats.get('size', 0) - stats.get('bits_set', 0)
        return stats
    
    def reset(self, m=None, k=None):
        """Reinicia el filtro con nuevos parámetros"""
        if m is None:
            m = self.m
        if k is None:
            k = self.k
        
        self.m = m
        self.k = k
        
        response = self._send_command(f"RESET {m} {k}")
        if response and response[0] == "OK":
            return True
        return False
    
    def get_size(self):
        """Retorna el tamaño del filtro"""
        return self.m
    
    def get_hash_count(self):
        """Retorna el número de funciones hash"""
        return self.k
    
    def __del__(self):
        """Cierra el proceso al destruir el objeto"""
        if self.process:
            try:
                self.process.stdin.write("QUIT\n")
                self.process.stdin.flush()
                self.process.terminate()
                self.process.wait(timeout=2)
            except:
                pass

