// Time zones for kotlinx-datetime (today's date in the user's zone), then the app.
// If the browser can't run it (Compose needs WebAssembly GC: Safari 18.2+, Chrome 119+, Firefox 120+), say so.
try {
  const JSJoda = await import('@js-joda/core');
  globalThis.JSJoda = JSJoda;
  await import('./js-joda-timezone.min.js?v=eae4d3bb5b');
  console.log('boot: tz ok');
  await import('./desaparecidos.mjs?v=eae4d3bb5b');
  console.log('boot: app module ok');
  if (location.search.indexOf('debug') >= 0) {
    const skiko = await import('./skiko.mjs?v=eae4d3bb5b');
    console.log('boot: skiko patched ' + String(skiko.skia_memGetChar).includes('finally'));
  }
} catch (error) {
  console.error(error);
  bootFailed(error);
}
