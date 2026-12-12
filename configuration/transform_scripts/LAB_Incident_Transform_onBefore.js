(function runTransformScript(source, map, log, target) {
  if ((source.u_lab_id + '').indexOf('LAB-INC-') != 0) { error = true; error_message = 'LAB guard: lab_id must start with LAB-INC-'; return; }
  // Never overwrite an existing incident: protects work done during troubleshooting exercises
  if (action == 'update') { ignore = true; log.info('LAB guard: ' + source.u_lab_id + ' already exists, skipped'); return; }
})(source, map, log, target);
