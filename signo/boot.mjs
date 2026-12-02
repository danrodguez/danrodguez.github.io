// Time zones for kotlinx-datetime (birth charts need the real offsets), then the app.
import * as JSJoda from '@js-joda/core';
globalThis.JSJoda = JSJoda;
await import('./js-joda-timezone.min.js');
await import('./signo.mjs');
