// FakeData Generator - Main JavaScript
const API_BASE = '/api';
let generatedData = [];
let availableTypes = [];

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    loadDataTypes();
    setupEventListeners();
    checkConnection();
    // Mostrar modal de conexión al cargar la página
    const connectModal = new bootstrap.Modal(document.getElementById('connectModal'));
    connectModal.show();
});

// Setup event listeners
function setupEventListeners() {
    document.getElementById('connect-btn').addEventListener('click', connectDatabase);
    document.getElementById('disconnect-btn').addEventListener('click', disconnectDatabase);
    document.getElementById('load-tables-btn').addEventListener('click', loadTables);
    document.getElementById('add-field-btn').addEventListener('click', addField);
    document.getElementById('generate-btn').addEventListener('click', generateData);
    document.getElementById('export-csv-btn').addEventListener('click', () => exportData('csv'));
    document.getElementById('export-json-btn').addEventListener('click', () => exportData('json'));
}

// Check database connection status
async function checkConnection() {
    try {
        const response = await fetch(`${API_BASE}/database/status`);
        const data = await response.json();
        updateConnectionStatus(data.connected);
    } catch (error) {
        console.error('Error checking connection:', error);
    }
}

// Update connection status UI
function updateConnectionStatus(connected) {
    const statusEl = document.getElementById('connection-status');
    const disconnectBtn = document.getElementById('disconnect-btn');
    const loadTablesBtn = document.getElementById('load-tables-btn');
    
    if (connected) {
        statusEl.className = 'alert alert-success connected';
        statusEl.innerHTML = '<i class="fas fa-check-circle"></i> Conectado';
        disconnectBtn.disabled = false;
        loadTablesBtn.disabled = false;
    } else {
        statusEl.className = 'alert alert-secondary disconnected';
        statusEl.innerHTML = '<i class="fas fa-circle-notch"></i> No conectado';
        disconnectBtn.disabled = true;
        loadTablesBtn.disabled = true;
    }
}

// Connect to database
async function connectDatabase() {
    const conn = {
        host: document.getElementById('db-host').value,
        port: parseInt(document.getElementById('db-port').value),
        database: document.getElementById('db-name').value,
        user: document.getElementById('db-user').value,
        password: document.getElementById('db-password').value
    };
    
    try {
        const response = await fetch(`${API_BASE}/database/connect`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(conn)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showAlert('success', data.message);
            updateConnectionStatus(true);
            bootstrap.Modal.getInstance(document.getElementById('connectModal')).hide();
        } else {
            showAlert('danger', data.detail || 'Error de conexión');
        }
    } catch (error) {
        showAlert('danger', 'Error: ' + error.message);
    }
}

// Disconnect from database
async function disconnectDatabase() {
    try {
        const response = await fetch(`${API_BASE}/database/disconnect`, {method: 'POST'});
        const data = await response.json();
        
        if (response.ok) {
            showAlert('info', data.message);
            updateConnectionStatus(false);
        }
    } catch (error) {
        showAlert('danger', 'Error: ' + error.message);
    }
}

// Load available data types
async function loadDataTypes() {
    try {
        const response = await fetch(`${API_BASE}/data-types`);
        const data = await response.json();
        availableTypes = data.types;
    } catch (error) {
        console.error('Error loading data types:', error);
    }
}

// Load database tables
async function loadTables() {
    try {
        const response = await fetch(`${API_BASE}/database/tables`);
        const data = await response.json();
        
        if (response.ok) {
            displayTables(data.tables);
            showAlert('success', `Cargadas ${data.count} tablas`);
        }
    } catch (error) {
        showAlert('danger', 'Error: ' + error.message);
    }
}

// Display tables list
function displayTables(tables) {
    const container = document.getElementById('tables-list');
    container.innerHTML = '';
    
    tables.forEach(table => {
        const card = document.createElement('div');
        card.className = 'card mb-2';
        card.innerHTML = `
            <div class="card-body">
                <h6><i class="fas fa-table"></i> ${table}</h6>
                <button class="btn btn-sm btn-primary" onclick="loadTableColumns('${table}')">
                    Ver Campos
                </button>
            </div>
        `;
        container.appendChild(card);
    });
}

// Load table columns
async function loadTableColumns(tableName) {
    try {
        const response = await fetch(`${API_BASE}/database/tables/${tableName}/columns`);
        const data = await response.json();
        
        if (response.ok) {
            // Switch to custom entity tab and populate fields
            document.getElementById('custom-tab').click();
            document.getElementById('entity-name').value = tableName;
            
            // Clear existing fields
            document.getElementById('fields-container').innerHTML = '';
            
            // Add fields from table
            data.columns.forEach(col => {
                addField(col.name, mapSQLTypeToFakerType(col.type));
            });
            
            showAlert('success', `Cargados ${data.count} campos de la tabla ${tableName}`);
        }
    } catch (error) {
        showAlert('danger', 'Error: ' + error.message);
    }
}

// Map SQL types to Faker types
function mapSQLTypeToFakerType(sqlType) {
    sqlType = sqlType.toLowerCase();
    if (sqlType.includes('varchar') || sqlType.includes('text')) return 'text';
    if (sqlType.includes('int')) return 'integer';
    if (sqlType.includes('float') || sqlType.includes('numeric')) return 'float';
    if (sqlType.includes('bool')) return 'boolean';
    if (sqlType.includes('date') && !sqlType.includes('time')) return 'date';
    if (sqlType.includes('timestamp') || sqlType.includes('datetime')) return 'datetime';
    return 'text';
}

// Add field row
function addField(name = '', type = 'name') {
    const container = document.getElementById('fields-container');
    const fieldId = Date.now();
    
    const fieldRow = document.createElement('div');
    fieldRow.className = 'field-row';
    fieldRow.id = `field-${fieldId}`;
    
    fieldRow.innerHTML = `
        <div class="row">
            <div class="col-md-5">
                <input type="text" class="form-control" placeholder="Nombre del campo" value="${name}" data-field-name>
            </div>
            <div class="col-md-5">
                <select class="form-select" data-field-type>
                    ${availableTypes.map(t => `<option value="${t}" ${t === type ? 'selected' : ''}>${t}</option>`).join('')}
                </select>
            </div>
            <div class="col-md-2">
                <button class="btn btn-danger" onclick="removeField(${fieldId})">
                    <i class="fas fa-trash"></i>
                </button>
            </div>
        </div>
    `;
    
    container.appendChild(fieldRow);
}

// Remove field
function removeField(fieldId) {
    document.getElementById(`field-${fieldId}`).remove();
}

// Generate data
async function generateData() {
    const entityName = document.getElementById('entity-name').value.trim();
    const recordCount = parseInt(document.getElementById('record-count').value);
    const locale = document.getElementById('locale-select').value;
    const insertToDB = document.getElementById('insert-to-db').checked;
    
    if (!entityName) {
        showAlert('warning', 'Ingresa el nombre de la entidad');
        return;
    }
    
    // Collect fields
    const fields = [];
    document.querySelectorAll('.field-row').forEach(row => {
        const name = row.querySelector('[data-field-name]').value.trim();
        const type = row.querySelector('[data-field-type]').value;
        if (name) {
            fields.push({name, type, params: {}});
        }
    });
    
    if (fields.length === 0) {
        showAlert('warning', 'Agrega al menos un campo');
        return;
    }
    
    const request = {entity_name: entityName, fields, count: recordCount, locale, insert_to_db: insertToDB};
    
    try {
        showAlert('info', 'Generando datos...');
        const response = await fetch(`${API_BASE}/generate`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(request)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            generatedData = data.data;
            showAlert('success', data.message);
            displayResults(data);
            document.getElementById('results-tab').click();
        } else {
            showAlert('danger', data.detail || 'Error generando datos');
        }
    } catch (error) {
        showAlert('danger', 'Error: ' + error.message);
    }
}

// Display results
function displayResults(data) {
    document.getElementById('results-info').innerHTML = `
        <i class="fas fa-check-circle"></i> 
        Generados ${data.total_records} registros. 
        ${data.inserted_to_db ? '✓ Insertados en BD' : ''}
    `;
    document.getElementById('results-info').className = 'alert alert-success';
    document.getElementById('export-buttons').style.display = 'block';
    
    // Create table
    if (data.data && data.data.length > 0) {
        const keys = Object.keys(data.data[0]);
        let html = '<table class="table table-striped table-hover"><thead><tr>';
        keys.forEach(key => html += `<th>${key}</th>`);
        html += '</tr></thead><tbody>';
        
        data.data.forEach(row => {
            html += '<tr>';
            keys.forEach(key => html += `<td>${row[key]}</td>`);
            html += '</tr>';
        });
        html += '</tbody></table>';
        
        document.getElementById('data-preview').innerHTML = html;
    }
}

// Export data
async function exportData(format) {
    if (generatedData.length === 0) {
        showAlert('warning', 'No hay datos para exportar');
        return;
    }
    
    const entityName = document.getElementById('entity-name').value.trim() || 'data';
    const filename = `${entityName}_${Date.now()}`;
    
    try {
        const response = await fetch(`${API_BASE}/export`, {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({data: generatedData, filename, format})
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showAlert('success', `Exportado: ${data.filepath}`);
            // Trigger download
            window.open(`${API_BASE}/export/download/${filename}.${format}`, '_blank');
        } else {
            showAlert('danger', data.detail || 'Error exportando');
        }
    } catch (error) {
        showAlert('danger', 'Error: ' + error.message);
    }
}

// Show alert
function showAlert(type, message) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed top-0 start-50 translate-middle-x mt-3`;
    alertDiv.style.zIndex = '9999';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    document.body.appendChild(alertDiv);
    
    setTimeout(() => alertDiv.remove(), 5000);
}
