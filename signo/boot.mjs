// Time zones for kotlinx-datetime (birth charts need the real offsets), then the app.
// If the browser can't run it (Compose needs WebAssembly GC: Safari 18.2+, Chrome 119+, Firefox 120+), say so.
try {
  const JSJoda = await import('@js-joda/core');
  globalThis.JSJoda = JSJoda;
  await import('./js-joda-timezone.min.js?v=b879004a57');
  console.log('boot: tz ok');
  await import('./signo.mjs?v=b879004a57');
  console.log('boot: app module ok');
  if (location.search.indexOf('debug') >= 0) {
    const skiko = await import('./skiko.mjs?v=b879004a57');
    console.log('boot: skiko patched ' + String(skiko.skia_memGetChar).includes('finally'));
  }
} catch (error) {
  console.error(error);
  document.getElementById('splash')?.remove();
  const old = document.getElementById('old');
  old.style.display = 'flex';
  document.getElementById('why').textContent = String(error && error.message || error).slice(0, 200);
}
