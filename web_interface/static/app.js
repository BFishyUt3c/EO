// API Base URL
const API_BASE = 'http://localhost:5000/api';

// Historial de consultas
let queryHistory = [];

// Cargar estadísticas al iniciar
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    setupNavigation();
    // Actualizar estadísticas cada 2 segundos
    setInterval(loadStats, 2000);
});

// Configurar navegación
function setupNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    const sections = document.querySelectorAll('.content-section');
    
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            const targetSection = item.getAttribute('data-section');
            
            // Actualizar nav activo
            navItems.forEach(nav => nav.classList.remove('active'));
            item.classList.add('active');
            
            // Mostrar sección correspondiente
            sections.forEach(section => section.classList.remove('active'));
            
            if (targetSection === 'dashboard') {
                document.getElementById('dashboard-section').classList.add('active');
            } else if (targetSection === 'insert') {
                document.getElementById('insert-section').classList.add('active');
            } else if (targetSection === 'query') {
                document.getElementById('query-section').classList.add('active');
            } else if (targetSection === 'history') {
                document.getElementById('history-section').classList.add('active');
            }
        });
    });
}

// Función para hacer peticiones a la API
async function apiRequest(endpoint, method = 'GET', body = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json',
        },
    };

    if (body) {
        options.body = JSON.stringify(body);
    }

    try {
        const response = await fetch(`${API_BASE}${endpoint}`, options);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Error en la petición');
        }
        
        return data;
    } catch (error) {
        console.error('Error:', error);
        showNotification(error.message, 'error');
        throw error;
    }
}

// Cargar estadísticas
async function loadStats() {
    try {
        const stats = await apiRequest('/stats');
        
        document.getElementById('stat-size').textContent = stats.bloom_filter.size.toLocaleString();
        document.getElementById('stat-hashes').textContent = stats.bloom_filter.hash_count;
        document.getElementById('stat-inserted').textContent = stats.urls_inserted.toLocaleString();
        document.getElementById('stat-queries').textContent = stats.queries_made.toLocaleString();
        document.getElementById('stat-positives').textContent = stats.positives_detected.toLocaleString();
        document.getElementById('stat-bits-set').textContent = stats.bloom_filter.bits_set.toLocaleString();
        
        const fillPercentage = stats.bloom_filter.fill_percentage.toFixed(2);
        document.getElementById('stat-fill').textContent = `${fillPercentage}%`;
        
        const progressFill = document.getElementById('progress-fill');
        progressFill.style.width = `${fillPercentage}%`;
        
        // Actualizar estado rápido
        const quickStatus = document.getElementById('quick-status');
        if (stats.urls_inserted > 0) {
            quickStatus.textContent = 'Activo';
            quickStatus.style.color = 'var(--success)';
        } else {
            quickStatus.textContent = 'Listo';
            quickStatus.style.color = 'var(--text-muted)';
        }
    } catch (error) {
        console.error('Error cargando estadísticas:', error);
    }
}

// Insertar URL
async function insertUrl() {
    const input = document.getElementById('insert-url');
    const url = input.value.trim();
    
    if (!url) {
        showNotification('Por favor ingresa una URL', 'warning');
        return;
    }
    
    try {
        const result = await apiRequest('/insert', 'POST', { url });
        showNotification('URL insertada correctamente', 'success');
        input.value = '';
        loadStats();
    } catch (error) {
        showNotification('Error al insertar URL', 'error');
    }
}

// Consultar URL
async function checkUrl() {
    const input = document.getElementById('check-url');
    const url = input.value.trim();
    
    if (!url) {
        showNotification('Por favor ingresa una URL', 'warning');
        return;
    }
    
    try {
        const result = await apiRequest('/check', 'POST', { url });
        const resultCard = document.getElementById('check-result');
        
        resultCard.className = `result-card show ${result.possibly_contains ? 'malicious' : 'safe'}`;
        resultCard.innerHTML = `
            <h3>
                ${result.possibly_contains 
                    ? '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg> URL Posiblemente Maliciosa'
                    : '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg> URL Segura'
                }
            </h3>
            <p><strong>URL:</strong> ${escapeHtml(result.url)}</p>
            <p><strong>Resultado:</strong> ${escapeHtml(result.message)}</p>
            <p class="note">${escapeHtml(result.note)}</p>
        `;
        
        // Agregar al historial
        addToHistory(url, result.possibly_contains, result.message);
        
        // Cambiar a sección de historial
        const historyNav = document.querySelector('[data-section="history"]');
        if (historyNav) {
            historyNav.click();
        }
        
        input.value = '';
        loadStats();
    } catch (error) {
        showNotification('Error al consultar URL', 'error');
    }
}

// Cargar desde archivo
async function loadFromFile() {
    const fileInput = document.getElementById('file-input');
    const file = fileInput.files[0];
    
    if (!file) {
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch(`${API_BASE}/load-file`, {
            method: 'POST',
            body: formData,
        });
        
        const result = await response.json();
        
        if (!response.ok) {
            throw new Error(result.error || 'Error al cargar archivo');
        }
        
        showNotification(`${result.inserted} URLs cargadas desde archivo`, 'success');
        fileInput.value = '';
        loadStats();
    } catch (error) {
        showNotification(error.message, 'error');
    }
}

// Reiniciar filtro
async function resetFilter() {
    const m = parseInt(document.getElementById('config-m').value);
    const k = parseInt(document.getElementById('config-k').value);
    
    if (!confirm(`¿Estás seguro de reiniciar el filtro? Se perderán todas las URLs insertadas.`)) {
        return;
    }
    
    try {
        const result = await apiRequest('/reset', 'POST', { m, k });
        showNotification('Filtro reiniciado correctamente', 'success');
        queryHistory = [];
        updateHistoryDisplay();
        loadStats();
    } catch (error) {
        showNotification('Error al reiniciar filtro', 'error');
    }
}

// Agregar al historial
function addToHistory(url, isMalicious, message) {
    const historyItem = {
        url,
        isMalicious,
        message,
        timestamp: new Date().toLocaleString('es-ES'),
    };
    
    queryHistory.unshift(historyItem);
    
    // Mantener solo las últimas 50 consultas
    if (queryHistory.length > 50) {
        queryHistory = queryHistory.slice(0, 50);
    }
    
    updateHistoryDisplay();
}

// Actualizar visualización del historial
function updateHistoryDisplay() {
    const historyList = document.getElementById('query-history');
    
    if (queryHistory.length === 0) {
        historyList.innerHTML = '';
        return;
    }
    
    historyList.innerHTML = queryHistory.map(item => `
        <div class="history-item-modern ${item.isMalicious ? 'malicious' : 'safe'}">
            <div class="history-item-url">${escapeHtml(item.url)}</div>
            <div class="history-item-result">${escapeHtml(item.message)}</div>
            <div class="history-item-time">${item.timestamp}</div>
        </div>
    `).join('');
}

// Función auxiliar para escapar HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Mostrar notificación mejorada
function showNotification(message, type = 'info') {
    // Remover notificaciones anteriores
    const existing = document.querySelectorAll('.notification-toast');
    existing.forEach(n => n.remove());
    
    const notification = document.createElement('div');
    notification.className = 'notification-toast';
    
    const icons = {
        success: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>',
        error: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>',
        warning: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>',
        info: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>'
    };
    
    const colors = {
        success: 'var(--success)',
        error: 'var(--danger)',
        warning: 'var(--warning)',
        info: 'var(--primary)'
    };
    
    notification.innerHTML = `
        <div class="notification-icon">${icons[type] || icons.info}</div>
        <div class="notification-message">${escapeHtml(message)}</div>
    `;
    
    notification.style.cssText = `
        position: fixed;
        top: 24px;
        right: 24px;
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 16px 20px;
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-left: 4px solid ${colors[type] || colors.info};
        border-radius: var(--radius);
        box-shadow: var(--shadow-xl);
        z-index: 10000;
        min-width: 300px;
        max-width: 400px;
        animation: slideInRight 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    `;
    
    const icon = notification.querySelector('.notification-icon');
    icon.style.cssText = `
        color: ${colors[type] || colors.info};
        flex-shrink: 0;
    `;
    
    const messageEl = notification.querySelector('.notification-message');
    messageEl.style.cssText = `
        color: var(--text-primary);
        font-weight: 500;
        flex: 1;
    `;
    
    document.body.appendChild(notification);
    
    // Remover después de 4 segundos
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 300);
    }, 4000);
}

// Permitir Enter en los inputs
document.addEventListener('DOMContentLoaded', () => {
    const insertInput = document.getElementById('insert-url');
    const checkInput = document.getElementById('check-url');
    
    if (insertInput) {
        insertInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                insertUrl();
            }
        });
    }
    
    if (checkInput) {
        checkInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                checkUrl();
            }
        });
    }
});

// Agregar estilos de animación para notificaciones
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
