(function runTransformScript(source, map, log, target) {
  if ((source.u_short_description + '').indexOf('LAB:') != 0) { error = true; error_message = 'LAB guard: title must start with LAB:'; return; }
  if (action == 'update') { ignore = true; log.info('LAB guard: article already exists, skipped'); return; }
})(source, map, log, target);
