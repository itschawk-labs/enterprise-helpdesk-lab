(function runTransformScript(source, map, log, target) {
  if ((source.u_name + '').indexOf('LAB-') != 0) { error = true; error_message = 'LAB guard: computer name must start with LAB-'; return; }
  if (source.u_serial_number.nil()) { error = true; error_message = 'LAB guard: serial_number is required for identification'; return; }
  // Route through Identification and Reconciliation Engine (IRE)
  var cmdbUtil = new CMDBTransformUtil();
  cmdbUtil.setDataSource('ImportSet');
  cmdbUtil.identifyAndReconcile(source, map, log);
  ignore = true;
  if (cmdbUtil.hasError()) { log.error('LAB IRE error: ' + cmdbUtil.getError()); source.sys_import_state_comment = 'IRE error: ' + cmdbUtil.getError(); }
  else { log.info('LAB IRE output: ' + cmdbUtil.getOutputPayload()); }
})(source, map, log, target);
