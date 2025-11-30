#include "BloomFilter.h"
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

using namespace std;

const string STATE_FILE = "bloom_filter_state.bin";

// Función para leer una línea de stdin de forma segura
string readLine() {
    string line;
    getline(cin, line);
    return line;
}

int main() {
    // Inicializar con valores por defecto
    size_t m = 500000;
    size_t k = 7;
    BloomFilter bf(m, k);
    
    // Intentar cargar estado previo
    if (bf.loadFromFile(STATE_FILE)) {
        cerr << "Estado cargado desde " << STATE_FILE << endl;
    }
    
    string command;
    while (getline(cin, command)) {
        if (command.empty()) continue;
        
        istringstream iss(command);
        string action;
        iss >> action;
        
        if (action == "INSERT") {
            string url;
            getline(iss, url);
            // Eliminar espacio inicial si existe
            if (!url.empty() && url[0] == ' ') {
                url = url.substr(1);
            }
            if (!url.empty()) {
                bf.insert(url);
                bf.saveToFile(STATE_FILE);
                cout << "OK" << endl;
            } else {
                cout << "ERROR: URL vacía" << endl;
            }
        }
        else if (action == "CHECK") {
            string url;
            getline(iss, url);
            if (!url.empty() && url[0] == ' ') {
                url = url.substr(1);
            }
            if (!url.empty()) {
                bool result = bf.possiblyContains(url);
                cout << (result ? "TRUE" : "FALSE") << endl;
            } else {
                cout << "ERROR: URL vacía" << endl;
            }
        }
        else if (action == "STATS") {
            size_t bitsSet = bf.getBitsSet();
            double fillPercent = bf.getFillPercentage();
            cout << "SIZE:" << bf.getSize() << endl;
            cout << "HASHES:" << bf.getHashCount() << endl;
            cout << "BITS_SET:" << bitsSet << endl;
            cout << "FILL_PERCENT:" << fillPercent << endl;
        }
        else if (action == "RESET") {
            size_t new_m, new_k;
            if (iss >> new_m >> new_k) {
                bf = BloomFilter(new_m, new_k);
                bf.saveToFile(STATE_FILE);
                cout << "OK" << endl;
            } else {
                cout << "ERROR: Parámetros inválidos" << endl;
            }
        }
        else if (action == "QUIT" || action == "EXIT") {
            break;
        }
        else {
            cout << "ERROR: Comando desconocido" << endl;
        }
        
        cout.flush();
    }
    
    // Guardar estado al salir
    bf.saveToFile(STATE_FILE);
    return 0;
}

