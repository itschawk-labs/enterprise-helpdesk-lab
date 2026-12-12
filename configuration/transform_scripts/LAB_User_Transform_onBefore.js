(function runTransformScript(source, map, log, target) {
  var em = (source.u_email + '').toLowerCase();
  var un = (source.u_user_name + '').toLowerCase();
  if (un.indexOf('lab.') != 0) { error = true; error_message = 'LAB guard: user_name must start with lab.'; return; }
  if (!/@example\.(com|org|net)$/.test(em)) { error = true; error_message = 'LAB guard: email must use example.com, example.org or example.net'; return; }
})(source, map, log, target);
