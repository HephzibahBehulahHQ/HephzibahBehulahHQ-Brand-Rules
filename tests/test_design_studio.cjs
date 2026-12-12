'use strict';
const assert=require('node:assert/strict');
const core=require('../assets/design-studio.js');
assert.equal(core.contrast('#000000','#ffffff'),21);
assert.equal(core.contrast('#ffffff','#ffffff'),1);
for(const[name,t]of Object.entries(core.PRESETS)){
 const clean=core.validateTheme(t);
 assert.deepEqual(core.decode(core.encode(clean)),clean,name+' round trip');
 for(const a of ['text','muted'])for(const b of ['surface','background'])assert.ok(core.contrast(clean.colors[a],clean.colors[b])>=4.5,name+' text contrast');
 assert.ok(core.contrast(core.ink(clean.colors.accent),clean.colors.accent)>=4.5,name+' button contrast');
 const css=core.css(t);assert.ok(css.includes('--hb-accent: '+t.colors.accent));assert.ok(!css.includes('http'));
}
for(const modify of [t=>t.radius=999,t=>t.size=0,t=>t.heading='url(https://attacker.invalid)',t=>t.colors.accent='red; background: url(x)',t=>t.colors.extra='#ffffff',t=>t.brand='__proto__',t=>t.title='',t=>t.extra=true]){
 const t=structuredClone(core.PRESETS.foundation);modify(t);assert.throws(()=>core.validateTheme(t));
}
assert.throws(()=>core.decode('{"schemaVersion":2,"theme":{}}'));
assert.throws(()=>core.decode('{"schemaVersion":1,"theme":{},"__proto__":{"polluted":true}}'));
assert.equal({}.polluted,undefined);
console.log('PASS: theme validation, seven accessible palettes, contrast calculation, JSON round-trip and safe CSS export');
