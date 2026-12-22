const rows = document.getElementById('equipmentRows');
const dialog = document.getElementById('equipmentDialog');
const form = document.getElementById('equipmentForm');
let equipment = [];

async function api(url, options = {}) {
  const response = await fetch(url, { headers: { 'Content-Type': 'application/json' }, ...options });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.error || data.message || 'Request failed');
  return data;
}
function render() {
  document.getElementById('totalCount').textContent = equipment.length;
  document.getElementById('availableCount').textContent = equipment.filter(x => x.status === 'Available').length;
  document.getElementById('inUseCount').textContent = equipment.filter(x => x.status === 'In Use').length;
  document.getElementById('maintenanceCount').textContent = equipment.filter(x => x.status === 'Maintenance').length;
  if (!equipment.length) { rows.innerHTML = '<tr><td colspan="4" class="empty">No equipment yet. Add your first item to get started.</td></tr>'; return; }
  rows.replaceChildren(...equipment.map(item => {
    const tr = document.createElement('tr');
    const name = document.createElement('td'); name.innerHTML = `<strong></strong><small class="item-id">EQ-${String(item.id).padStart(4,'0')}</small>`; name.querySelector('strong').textContent = item.name;
    const type = document.createElement('td'); type.textContent = item.type;
    const status = document.createElement('td'); const select = document.createElement('select'); select.className = 'status-select';
    ['Available','In Use','Maintenance'].forEach(s => { const option = document.createElement('option'); option.value = s; option.textContent = s; option.selected = item.status === s; select.append(option); });
    select.addEventListener('change', async () => { try { await api(`/api/equipment/${item.id}`, { method:'PUT', body:JSON.stringify({status:select.value}) }); } catch(e) { alert(e.message); await load(); } }); status.append(select);
    const actions = document.createElement('td'); actions.className = 'actions';
    const edit = document.createElement('button'); edit.className = 'text-btn'; edit.textContent = 'Edit'; edit.onclick = () => openDialog(item);
    const del = document.createElement('button'); del.className = 'text-btn danger'; del.textContent = 'Delete'; del.onclick = async () => { if (confirm(`Delete ${item.name}?`)) { try { await api(`/api/equipment/${item.id}`, {method:'DELETE'}); } catch(e) { alert(e.message); } } };
    actions.append(edit, del); tr.append(name,type,status,actions); return tr;
  }));
}
async function load() { try { equipment = await api('/api/equipment'); render(); } catch(e) { rows.innerHTML = `<tr><td colspan="4" class="empty">${e.message}</td></tr>`; } }
function openDialog(item = null) { form.reset(); document.getElementById('formError').textContent = ''; document.getElementById('equipmentId').value = item?.id || ''; document.getElementById('dialogTitle').textContent = item ? 'Edit equipment' : 'Add equipment'; document.getElementById('equipmentName').value = item?.name || ''; document.getElementById('equipmentType').value = item?.type || ''; document.getElementById('equipmentStatus').value = item?.status || 'Available'; dialog.showModal(); }
document.getElementById('addBtn').onclick = () => openDialog();
document.getElementById('closeBtn').onclick = document.getElementById('cancelBtn').onclick = () => dialog.close();
form.addEventListener('submit', async event => { event.preventDefault(); const id = document.getElementById('equipmentId').value; const body = { name:document.getElementById('equipmentName').value.trim(), type:document.getElementById('equipmentType').value.trim(), status:document.getElementById('equipmentStatus').value }; try { await api(id ? `/api/equipment/${id}` : '/api/equipment', {method:id?'PUT':'POST', body:JSON.stringify(body)}); dialog.close(); } catch(e) { document.getElementById('formError').textContent = e.message; } });
const socket = io(); socket.on('equipment_changed', load);
load();
