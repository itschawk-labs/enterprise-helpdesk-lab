(function runTransformScript(source, map, log, target) {
  ignore = true; // all writes go through the Identification and Reconciliation Engine
  var allowed = ['cmdb_ci_win_server','cmdb_ci_linux_server','cmdb_ci_ip_router','cmdb_ci_ip_switch','cmdb_ci_ip_firewall','cmdb_ci_storage_server'];
  var cls = (source.u_ci_class + '').trim();
  if (allowed.indexOf(cls) < 0) { error = true; error_message = 'LAB guard: ci_class not in allowed list: ' + cls; return; }
  if ((source.u_name + '').indexOf('LAB-') != 0) { error = true; error_message = 'LAB guard: name must start with LAB-'; return; }
  if (source.u_serial_number.nil()) { error = true; error_message = 'LAB guard: serial_number is required for identification'; return; }
  function ref(table, field, value) {
    if (!value) return '';
    var gr = new GlideRecord(table);
    return gr.get(field, value) ? gr.getUniqueValue() : '';
  }
  var v = {
    name: source.u_name + '', serial_number: source.u_serial_number + '', ip_address: source.u_ip_address + '',
    mac_address: source.u_mac_address + '', model_number: source.u_model_number + '', short_description: source.u_short_description + '',
    correlation_id: source.u_ci_id + '', install_status: (source.u_install_status + '') || '1'
  };
  if (cls.indexOf('server') > -1) { v.os = source.u_os + ''; v.os_version = source.u_os_version + ''; }
  var mfr = ref('core_company', 'name', source.u_manufacturer + ''); if (mfr) v.manufacturer = mfr;
  var mdl = new GlideRecord('cmdb_model'); mdl.addQuery('name', source.u_model_number + ''); if (mfr) mdl.addQuery('manufacturer', mfr); mdl.query();
  if (!mdl.next()) { error = true; error_message = 'LAB guard: product model not found: ' + source.u_model_number; return; }
  v.model_id = mdl.getUniqueValue();
  var grp = ref('sys_user_group', 'name', source.u_support_group + ''); if (grp) v.support_group = grp;
  var co = ref('core_company', 'name', source.u_company + ''); if (co) v.company = co;
  for (var k in v) { if (v[k] === '' || v[k] === 'undefined') delete v[k]; }
  var payload = { items: [ { className: cls, values: v } ] };
  var res = JSON.parse(sn_cmdb.IdentificationEngine.createOrUpdateCI('ImportSet', new global.JSON().encode(payload)));
  var item = res.items && res.items[0];
  if (!item || !item.sysId || (item.errors && item.errors.length)) {
    error = true; error_message = 'LAB IRE error: ' + new global.JSON().encode(item ? item.errors : res); return;
  }
  log.info('LAB IRE ' + item.operation + ' ' + cls + ' ' + item.sysId);
})(source, map, log, target);
