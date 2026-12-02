// Time zones for kotlinx-datetime (today's date in the user's zone), then the app.
// If the browser can't run it (Compose needs WebAssembly GC: Safari 18.2+, Chrome 119+, Firefox 120+), say so.
try {
  const JSJoda = await import('@js-joda/core');
  globalThis.JSJoda = JSJoda;
  await import('./js-joda-timezone.min.js');
  console.log('boot: tz ok');
  await import('./cumple.mjs');
  console.log('boot: app module ok');
} catch (error) {
  console.error(error);
  document.getElementById('splash')?.remove();
  document.getElementById('old').style.display = 'flex';
  document.getElementById('why').textContent = String(error && error.message || error).slice(0, 200);
}
